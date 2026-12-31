# ============================================================================
# FICHIER : extras.py  -  LES SOURCES HORS ORACLE
# ----------------------------------------------------------------------------
# Rôle dans le projet : le jeu de données doit couvrir 3 TYPES de sources. Oracle (CSV) est produit
# par facts.py / dims.py / writers.py. Ce fichier fabrique les deux autres :
#   - une "API REST" : le fichier JSON de l'indice gazole ;
#   - des fichiers Excel : la liste des agences et les budgets annuels.
# L'indice gazole sert aussi à calculer la surcharge carburant facturée (voir facts.py),
# donc l'API et la base de données se recoupent.
# ============================================================================

"""Sources hors Oracle : fichiers Excel (agences, budget) et endpoint API de l'indice gazole - données fictives."""
import json
import os
from datetime import date

# openpyxl = bibliothèque Python qui lit et écrit des fichiers Excel. Workbook = un classeur Excel vide.
from openpyxl import Workbook
# Mise en forme Excel : police (gras, taille) et couleur de fond des cellules.
from openpyxl.styles import Font, PatternFill

# On réutilise le calendrier de config.py (saisonnalité par mois, boucle sur les mois).
from .config import MONTH_FACTOR, month_iter
# On réutilise la liste des agences et les listes de noms / prénoms inventés de dims.py.
from .dims import AGENCES, NOMS, PRENOMS

# Noms abrégés des mois pour les titres de colonnes du budget Excel.
MOIS_FR = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


# Fabrique l'indice gazole mensuel FICTIF, sous forme { (année, mois): valeur }.
def gazole_index(config, random_generator):
    """Indice gazole mensuel FICTIF (base 150 = pas de surcharge)."""
    # index_by_month = résultat. current_value = valeur de départ : 168 (100 = prix de 2010 ; 150 = pas de surcharge).
    index_by_month, current_value = {}, 168.0
    for year, month in month_iter(config.start, config.end):
        # La valeur varie de -3 % à +3 % par rapport au mois précédent, bornée entre 135 et 195 pour rester réaliste.
        current_value = max(135.0, min(195.0, current_value * random_generator.uniform(.97, 1.03)))
        index_by_month[(year, month)] = round(current_value, 1)
    return index_by_month


# Écrit l'indice dans un fichier JSON qui imite la réponse d'une API REST (endpoint GET /indice_gazole).
def write_gazole_api(path, index_by_month):
    """Indice gazole exposé comme un endpoint de l'API REST (GET /indice_gazole).

    Remplace l'ancienne page web à scraper : mêmes valeurs, mais servies en JSON par l'API,
    à côté de l'endpoint des problèmes voyage (voya_pb). Les valeurs alimentent toujours la
    surcharge gazole facturée (TAXD, FRNT = 'GAZ'), donc l'API et la base se recoupent.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Contenu du JSON : quelques métadonnées + la liste des valeurs.
    body = {
        # Nom et base de l'indice (100 = 2010) et périodicité mensuelle.
        "indice": "Indice gazole professionnel",
        "base": "100 = 2010",
        "periodicite": "mensuelle",
        # Date du jour : seule donnée qui change d'un jour à l'autre (le reste dépend de la seed).
        "mise_a_jour": date.today().isoformat(),
        "avertissement": "Données FICTIVES générées pour un exercice de data engineering.",
        "total_items": len(index_by_month),
        # Une entrée par mois, au format {"periode": "2024-03", "valeur": 171.2}, du plus récent au plus ancien.
        "items": [{"periode": f"{year}-{month:02d}", "valeur": value} for (year, month), value in sorted(index_by_month.items(), reverse=True)],
    }
    with open(path, "w", encoding="utf-8") as json_file:
        json.dump(body, json_file, ensure_ascii=False, indent=1)


# Écrit le fichier Excel REF_AGENCES.xlsx : un petit référentiel des agences.
def write_agences_xlsx(path, random_generator):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Agences"
    worksheet.append(["Code agence OMP", "Code agence SAP", "Libellé agence", "Code postal", "Ville", "Responsable", "Date ouverture", "Active"])
    for cell in worksheet[1]:
        cell.font = Font(bold=True)
    # Une ligne par agence, prise dans la liste de dims.py.
    for agency_index, (code, city_name, postal_code) in enumerate(AGENCES):
        # Code OMP, code SAP fictif (FR10, FR11...), libellé ; l'agence "07" est marquée "NE PAS UTILISER" (règle métier à exclure).
        worksheet.append([code, f"FR{10 + agency_index}", f"AGENCE {city_name}" if code != "07" else "AGENCE TECHNIQUE (NE PAS UTILISER)", postal_code,
                          # Ville, responsable (nom inventé), date d'ouverture aléatoire, et "Oui/Non" selon que l'agence est active.
                          city_name if code != "07" else "CHAMBERY", f"{random_generator.choice(PRENOMS).title()} {random_generator.choice(NOMS).title()}",
                          date(1995 + random_generator.randint(0, 20), random_generator.randint(1, 12), 1), "Oui" if code != "07" else "Non"])
    workbook.save(path)


# Écrit un budget de chiffre d'affaires par client et par mois, un fichier par année : BUDGET_CA_2023.xlsx, etc.
# Format volontairement "tableur de contrôleur de gestion" : montants en k€, mois en colonnes, titre sur 3 lignes, formules.
def write_budget_xlsx(folder, config, dims, random_generator):
    """Budget de CA par client et par mois, au format 'tableur métier' (en k€, mois en colonnes)."""
    os.makedirs(folder, exist_ok=True)
    # On garde les 150 plus gros clients (triés par poids commercial décroissant).
    top_clients = sorted(dims.rows["CLTS"].values(), key=lambda client_row: -client_row["_W"])[:150]
    # Somme des poids de tous les clients : sert à calculer la part de chacun.
    total_weight = sum(client_row["_W"] for client_row in dims.rows["CLTS"].values())
    monthly_revenue = config.orders_per_workday * 21 * 340        # CA mensuel moyen estimé (€)
    # Un classeur par année, du début de la simulation jusqu'à l'année suivant la fin (budget prévisionnel).
    for year in range(config.start.year, config.end.year + 2):
        # Garde-fou : ne jamais dépasser N+1 (ne se déclenche pas en pratique).
        if year > config.end.year + 1:
            break
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = f"Budget {year}"
        worksheet["A1"] = f"BUDGET CHIFFRE D'AFFAIRES TRANSPORT {year} - en k€ HT"
        worksheet["A1"].font = Font(bold=True, size=14)
        # Cellule A2 : sous-titre rappelant que les données sont fictives.
        worksheet["A2"] = "Document de travail contrôle de gestion - données fictives"
        # Ligne 3 laissée vide (comme dans un vrai document de travail).
        worksheet.append([])
        # Ligne 4 : en-têtes (Agence, Code client, Client, un mois par colonne, Total).
        worksheet.append(["Agence", "Code client", "Client"] + [f"{MOIS_FR[month_index]} {year % 100:02d}" for month_index in range(12)] + ["Total"])
        for cell in worksheet[4]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="305496")
        # Coefficient de croissance de cette année par rapport à la première année.
        growth = (1 + config.yearly_growth) ** (year - config.start.year)
        for client_row in top_clients:
            # Part du client dans l'activité totale (son poids / somme des poids).
            share = client_row["_W"] / total_weight
            # Pour chaque mois : part x CA mensuel x saisonnalité x croissance x petit aléa (-10 % à +15 %), divisé par 1000 pour être en k€.
            monthly_amounts = [round(share * monthly_revenue * MONTH_FACTOR[month_index + 1] * growth * random_generator.uniform(.9, 1.15) / 1000, 1) for month_index in range(12)]
            # Numéro de la ligne Excel qui va être écrite (utile pour la formule).
            row_number = worksheet.max_row + 1
            # Écrit la ligne : agence, code client, nom, 12 montants mensuels, puis une VRAIE formule Excel de total (=SUM(D..:O..)).
            worksheet.append([client_row["_AGCE"], client_row["CLT"], client_row["ENS1"]] + monthly_amounts + [f"=SUM(D{row_number}:O{row_number})"])
        worksheet.append([])
        last_row = worksheet.max_row
        # Ligne TOTAL : une formule SUM par mois, plus le total général.
        worksheet.append(["", "", "TOTAL"] + [f"=SUM({chr(68 + month_index)}5:{chr(68 + month_index)}{last_row - 1})" for month_index in range(12)] + [f"=SUM(P5:P{last_row - 1})"])
        # Enregistre BUDGET_CA_<année>.xlsx dans le dossier excel/.
        workbook.save(os.path.join(folder, f"BUDGET_CA_{year}.xlsx"))
