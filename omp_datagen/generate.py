#!/usr/bin/env python3
# ============================================================================
# FICHIER : generate.py  -  LE CHEF D'ORCHESTRE
# ----------------------------------------------------------------------------
# C'est LE script que l'on lance :  python3 generate.py
# Il ne fabrique pas de données lui-même : il appelle les autres fichiers, dans l'ordre.
# Déroulé :
#   1. lire les options de la ligne de commande et créer la configuration ;
#   2. préparer les "ouvriers" : plan des tables, remplisseur, référentiels, faits, writer ;
#   3. écrire les sources hors Oracle (API gazole, Excel) ;
#   4. écrire la "photo" initiale des référentiels (fichiers *_INIT_*) ;
#   5. BOUCLE PRINCIPALE, mois par mois : créer les commandes du mois, les facturer, les écrire en CSV ;
#   6. fermer les fichiers et afficher le bilan.
# ============================================================================

"""Générateur de données FICTIVES au format OMP (projet BI SATM 2.0) - environ 5 M de lignes.

Simule ~4 ans d'activité continue (saisonnalité, jours fériés, trêve de Noël, croissance),
produit des extractions mensuelles telles qu'un middleware les déposerait (fichiers par
table et par mois, mises à jour incluses), deux sources hors Oracle (API JSON et fichiers Excel)
et injecte des anomalies de qualité tracées dans output/_verite_terrain/.

Usage :
    python3 generate.py                      # paramètres par défaut
    python3 generate.py --orders 200 --error-rate 0.05 --start 2024-01-01 --out ./out
"""
# Lecture des options passées en ligne de commande (--orders, --seed...).
import argparse
import os
import random
import sys
import time
# Dictionnaire qui crée automatiquement une liste vide pour une nouvelle clé.
from collections import defaultdict
from datetime import date, timedelta

# Permet de trouver le dossier omp_gen/ même si on lance le script depuis un autre répertoire.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# anomalies.py : l'abîmeur de données.
from omp_gen.anomalies import Injector
from omp_gen.config import Config, day_factor, days_of_month, month_end, month_iter   # noqa: E402
from omp_gen.dims import Dims         
from omp_gen.extras import gazole_index, write_agences_xlsx, write_budget_xlsx, write_gazole_api  # noqa: E402
from omp_gen.facts import Facts       
from omp_gen.schema import load_schema
from omp_gen.values import Filler, format_value
from omp_gen.writers import FILE_ANOMALIES, Writer

# Les 7 tables de FAITS (qui bougent chaque mois) : commandes, ordres de transport, voyages, séquences, factures, commandes supprimées
FACT_TABLES = ["ORTR", "OTTP", "VOYA", "SEQC", "TAXE", "TAXD", "OTSU"]
# Les 5 tables de RÉFÉRENTIELS (qui évoluent peu) : activités, agents, clients, produits, prestations
DIM_TABLES = ["ACTI", "AGEN", "CLTS", "PROD", "PRST"]
VOYA_NEW_COL_FROM = (2026, 3)        # évolution de schéma : nouvelle colonne dans VOYA


# Fonction principale du script.
def main():
    # Prépare le lecteur d'options. La description affichée par --help est le docstring du début du fichier.
    argument_parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    argument_parser.add_argument("--start", default="2023-01-01")
    argument_parser.add_argument("--end", default="2026-11-30")
    argument_parser.add_argument("--orders", type=float, default=Config.orders_per_workday, help="commandes par jour ouvré normal")
    argument_parser.add_argument("--error-rate", type=float, default=Config.error_rate)
    argument_parser.add_argument("--seed", type=int, default=Config.seed)
    argument_parser.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    arguments = argument_parser.parse_args()
    # Crée la configuration à partir des options (les dates sont converties du texte en vraies dates).
    config = Config(start=date.fromisoformat(arguments.start), end=date.fromisoformat(arguments.end), orders_per_workday=arguments.orders,
                    error_rate=arguments.error_rate, seed=arguments.seed, out=arguments.out)
    start_time = time.time()
    # LE générateur de hasard principal, initialisé avec la seed : tout le reste en dépend.
    random_generator = random.Random(config.seed)
    schema = load_schema(os.path.join(os.path.dirname(os.path.abspath(__file__)), "metadata"))
    # Réservoirs de clés valides (clients, camions...). Vides pour l'instant ; dims.py les remplira.
    pools = {}
    filler = Filler(schema, pools, config.seed)
    dims = Dims(config, schema, filler, random_generator)
    # Fabrique l'état de départ : 1300 clients, 475 agents, produits, prestations
    dims.build_initial()
    # Calcule l'indice gazole mensuel (extras.py). Il servira aussi à facturer la surcharge carburant.
    gazole_indexes = gazole_index(config, random_generator)
    facts = Facts(config, dims, filler, random_generator, gazole_indexes)
    # Crée l'écrivain de fichiers, avec l'abîmeur de données branché dessus (2 %).
    writer = Writer(config.out, schema, Injector(schema, random_generator, config.error_rate), random_generator)
    # Dossier des CSV "venant d'Oracle".
    oracle_output_dir = os.path.join(config.out, "oracle_omp")
    months = list(month_iter(config.start, config.end))

    # fichiers volontairement cassés (structure) : tirés au hasard parmi les extractions de faits
    # On prévoit à l'avance 12 pannes de fichiers entiers.
    for _ in range(config.file_error_count):
        # Un mois au hasard (jamais le tout premier).
        year, month = random_generator.choice(months[1:])
        table_name = random_generator.choice(["ORTR", "VOYA", "SEQC", "TAXD", "OTTP"])
        # On note la panne prévue : (table, nom du fichier du mois) -> type de panne. Elle sera appliquée par writers.py au moment d'écrire ce fichier.
        writer.planned_file_errors[(table_name, f"{table_name}_{year}{month:02d}.csv")] = random_generator.choice(FILE_ANOMALIES)

    # sources hors Oracle : 3 sources au total = base Oracle (CSV) + API REST (JSON) + fichiers Excel
    # Écrit api/indice_gazole/indice_gazole.json (source API n°1).
    write_gazole_api(os.path.join(config.out, "api", "indice_gazole", "indice_gazole.json"), gazole_indexes)
    write_agences_xlsx(os.path.join(config.out, "excel", "REF_AGENCES.xlsx"), random_generator)
    # Écrit excel/BUDGET_CA_<année>.xlsx : un budget par année (source fichier).
    write_budget_xlsx(os.path.join(config.out, "excel"), config, dims, random_generator)
    # Note l'évolution de schéma n°1 dans la vérité terrain.
    writer.schema_changes.append((f"{VOYA_NEW_COL_FROM[0]}-{VOYA_NEW_COL_FROM[1]:02d}-01", "VOYA", "AJOUT_COLONNE",
                                  "nouvelle colonne CO2_REEL_KG (émissions réelles du voyage, kg) en fin de fichier"))

    # chargement initial des référentiels
    # Étiquette de date pour les fichiers initiaux, ex. "20230101".
    init_tag = f"{config.start.year}{config.start.month:02d}{config.start.day:02d}"
    for table_name in DIM_TABLES:
        # On écrit un fichier complet "_INIT_" : la photo de départ au 1er janvier 2023.
        writer.write_table(table_name, list(dims.rows.get(table_name, {}).values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_INIT_{init_tag}.csv"))
    # On vide la liste des changements : ils viennent d'être écrits dans les fichiers INIT, il ne faut pas les réécrire le mois suivant.
    dims.pop_changes()

    queue = defaultdict(list)          # (année, mois) -> commandes à (ré)extraire
    side_facts_queue = defaultdict(list)         # (année, mois) -> faits secondaires datés
    emitted = {}                       # (table, pk) -> empreinte de la dernière version émise

    # BOUCLE PRINCIPALE : on simule un mois après l'autre, du premier au dernier.
    for year, month in months:
        # Date de "photo" du mois : la fin du mois. Une commande est "vue" telle qu'elle est à cette date.
        month_last_day = min(month_end(year, month), config.end)
        if (year, month) != months[0]:
            # Les référentiels évoluent : nouveaux clients, départs de conducteurs, déménagements... (c'est la matière des SCD).
            dims.evolve(year, month, date(year, month, 1))
        # Contenu du mois : { table: [lignes à écrire] }. Vide au départ.
        batch = defaultdict(list)
        # 1. nouvelles commandes du mois
        # ÉTAPE 1 - création des commandes. Pour chaque jour du mois
        for day in days_of_month(year, month, config):
            # Nombre moyen attendu ce jour = commandes par jour normal x coefficient du jour (férié, week-end, saison, croissance).
            expected_orders = config.orders_per_workday * day_factor(day, config)
            # Nombre réel : tirage autour de la moyenne (loi normale, écart = racine de la moyenne) pour que chaque jour soit un peu différent ; jamais négatif.
            order_count = max(0, round(random_generator.gauss(expected_orders, expected_orders ** .5))) if expected_orders > 0 else 0
            for _ in range(order_count):
                # On crée la commande complète (client, produit, trajets, dates de livraison, facturation...). 3 % sont des annulations.
                order = facts.new_order(day, cancelled=random_generator.random() < .03)
                # Une commande n'est pas extraite une seule fois : on liste les mois où elle change (création, livraison, facture)
                for extraction_month in facts.extraction_months(order):
                    # Et on la place dans la file d'attente de chacun de ces mois.
                    queue[extraction_month].append(order)
        # Les commandes à traiter CE mois-ci (créées ce mois ou venues des mois précédents).
        orders_this_month = queue.pop((year, month), [])
        # 2. facturation (avant rendu, pour que FAC / TAXE soient visibles)
        # ÉTAPE 2 - facturation. Pour chaque commande à traiter
        for order in orders_this_month:
            if order["DTFAC"] and (order["DTFAC"].year, order["DTFAC"].month) == (year, month) and not order.get("billed"):
                # On la rattache à la facture client du mois et on crée ses lignes de facture (TAXD).
                facts.bill(order)
                order["billed"] = True
        # 3. rendu des commandes (seules les lignes nouvelles ou modifiées sont extraites)
        # ÉTAPE 3 - rendu. Pour chaque commande à traiter
        for order in orders_this_month:
            # Facts.render() la "photographie" telle qu'elle est visible à la fin du mois : lignes d'ORTR, OTTP, VOYA, SEQC.
            for table, rows in facts.render(order, month_last_day).items():
                pk_cols = schema[table].pk
                for table_row in rows:
                    key = (table,) + tuple(table_row[column_name] for column_name in pk_cols)
                    # Son "empreinte" : un nombre calculé à partir de TOUTES ses valeurs. Deux lignes identiques ont la même empreinte.
                    row_signature = hash(tuple(format_value(table_row.get(column_name)) for column_name in schema[table].colnames))
                    # Si la ligne est nouvelle OU si ses valeurs ont changé depuis la dernière extraction
                    if emitted.get(key) != row_signature:
                        # On mémorise sa nouvelle empreinte
                        emitted[key] = row_signature
                        # Et on l'ajoute au fichier du mois. Une ligne inchangée n'est PAS réécrite : c'est le principe d'une extraction incrémentale (les lignes modifiées reviennent avec la même clé : cas du MERGE).
                        batch[table].append(table_row)
            if order["last_liv"] and (order["last_liv"].year, order["last_liv"].month) == (year, month):
                # On génère ses problèmes de voyage éventuels (VOYA_PB).
                for table, items in facts.side_facts(order).items():
                    filled_rows_by_version = {}
                    # Pour chaque version (V1 = ouverture, V2 = mise à jour / clôture)
                    for version, event_date, row in items:
                        if event_date > config.end:
                            continue
                        if version == "V2" and "V1" in filled_rows_by_version:
                            # On repart de la V1 et on n'y change que ce qui a bougé (même clé, valeurs mises à jour).
                            row = {**filled_rows_by_version["V1"], **row}
                        else:
                            row = filler.fill(table, row, random_generator, event_date)
                        filled_rows_by_version[version] = row
                        # On la place dans la file du mois où elle sera extraite (la date de l'événement).
                        side_facts_queue[(event_date.year, event_date.month)].append((table, row))
            if order["cancelled"] and (order["DTSUP"].year, order["DTSUP"].month) == (year, month):
                # Elle disparaît d'ORTR et on écrit une ligne dans OTSU (table des commandes supprimées) : une suppression à détecter par le pipeline.
                batch["OTSU"].append(facts.otsu_row(order))
        # 4. factures du mois
        # ÉTAPE 4 - clôture des factures clients du mois : en-têtes (TAXE) et lignes (TAXD).
        customer_invoice_headers, customer_invoice_lines = facts.close_invoices(year, month)
        batch["TAXE"] += customer_invoice_headers
        batch["TAXD"] += customer_invoice_lines
        api_rows = [row for _, row in side_facts_queue.pop((year, month), [])]
        # 5. écriture
        # ÉTAPE 5 - écriture. Étiquette du mois, ex. "202403".
        month_tag = f"{year}{month:02d}"
        for table_name in FACT_TABLES:
            extra_columns = None
            if table_name == "VOYA" and (year, month) >= VOYA_NEW_COL_FROM:
                # On ajoute une valeur dans chaque ligne pour la nouvelle colonne CO2_REEL_KG (0,82 kg par km réalisé, vide sinon)
                for table_row in batch[table_name]:
                    table_row["CO2_REEL_KG"] = int(table_row["KMS"] * 0.82) if isinstance(table_row.get("KMS"), int) and table_row.get("ETAT") == "R" else None
                # Et on dit à l'écrivain d'ajouter cette colonne en fin de fichier.
                extra_columns = ["CO2_REEL_KG"]
            # Écrit le fichier oracle_omp/<TABLE>/<TABLE>_AAAAMM.csv (en abîmant 2 % des lignes).
            writer.write_table(table_name, batch[table_name], os.path.join(oracle_output_dir, table_name, f"{table_name}_{month_tag}.csv"), extra_cols=extra_columns)
        # Écrit les pages JSON de l'API pour les problèmes de voyage du mois.
        writer.write_api("VOYA_PB", api_rows, os.path.join(config.out, "api", "voya_pb", str(year), f"{month:02d}"))
        # Pour chaque référentiel ayant changé ce mois-ci (nouveaux clients, départs...)
        for table_name, changed_rows in dims.pop_changes().items():
            # Et on écrit un petit fichier "delta" mensuel ne contenant que les lignes modifiées (matière pour les SCD).
            writer.write_table(table_name, list(changed_rows.values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_{month_tag}.csv"))
        # Affiche une ligne de progression : mois, nombre de lignes de faits, temps écoulé.
        print(f"{month_tag} : {sum(len(table_rows) for table_rows in batch.values()):6d} lignes faits | {time.time() - start_time:5.0f}s", flush=True)

    # Fin de la boucle : on ferme les fichiers et on écrit la vérité terrain (anomalies par fichier, évolutions de schéma, volumes).
    writer.close()
    total_rows = sum(writer.volumes.values())
    print(f"\nTerminé : {total_rows:,} lignes en {time.time() - start_time:.0f}s -> {config.out}".replace(",", " "))
    # Puis le détail table par table, de la plus grosse à la plus petite.
    for table_name, row_count in sorted(writer.volumes.items(), key=lambda item: -item[1]):
        print(f"  {table_name:10s} {row_count:9,d}".replace(",", " "))


# Ce bloc ne s'exécute que si on lance ce fichier directement (python3 generate.py), pas s'il est importé.
if __name__ == "__main__":
    main()
