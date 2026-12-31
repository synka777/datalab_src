# ============================================================================
# FICHIER : writers.py  -  L'ÉCRITURE DES FICHIERS
# ----------------------------------------------------------------------------
# Rôle dans le projet : c'est le DERNIER maillon avant le disque. La classe Writer :
#   1. reçoit des lignes propres (dictionnaires Python) de generate.py ;
#   2. demande à anomalies.py de les abîmer (2 %) ;
#   3. écrit un fichier CSV par table et par mois (comme le ferait un middleware) ;
#   4. écrit les pages JSON de l'API voya_pb ;
#   5. casse volontairement quelques fichiers entiers (fichier vide, mauvais encodage...) ;
#   6. consigne TOUT dans _verite_terrain/ : la liste des erreurs injectées (le "corrigé").
# ============================================================================

"""Écriture des fichiers (CSV Oracle, JSON "API") + vérité terrain."""
import csv
import json
import os
from datetime import date, datetime

# fmt() = conversion d'une valeur Python en texte CSV (voir values.py).
from .values import format_value

# Les 7 façons de casser un FICHIER ENTIER : colonne en trop, colonne manquante, dernière ligne coupée,
# mauvais encodage, fichier vide, mauvais séparateur, en-tête absent. generate.py en tire 12 au hasard.
FILE_ANOMALIES = ["EXTRA_COLUMN", "MISSING_COLUMN", "TRUNCATED_LAST_LINE", "WRONG_ENCODING",
                  "EMPTY_FILE", "WRONG_DELIMITER", "NO_HEADER"]


# L'objet qui écrit tout. Il est créé une seule fois par generate.py.
class Writer:
    # Constructeur : dossier de sortie, plan des tables, injecteur d'anomalies et générateur de hasard.
    def __init__(self, out, schema, injector, random_generator):
        self.out, self.schema, self.injector, self.random_generator = out, schema, injector, random_generator
        # Dossier _verite_terrain : la "vérité terrain", c'est-à-dire la liste exacte des erreurs injectées. NE PAS ingérer dans le pipeline.
        self.ground_truth_dir = os.path.join(out, "_verite_terrain")
        os.makedirs(self.ground_truth_dir, exist_ok=True)
        # Ouvre le fichier anomalies_lignes.csv (une ligne par anomalie injectée), qui restera ouvert pendant toute la génération.
        self.ground_truth_file = open(os.path.join(self.ground_truth_dir, "anomalies_lignes.csv"), "w", newline="", encoding="utf-8")
        self.ground_truth_writer = csv.writer(self.ground_truth_file, delimiter=";")
        # En-têtes : quel fichier, quelle ligne, quelle table, quelle clé, quelle colonne, quel type d'anomalie, valeur d'origine, valeur injectée.
        self.ground_truth_writer.writerow(["fichier", "ligne", "table", "cle_primaire", "colonne", "type_anomalie", "valeur_origine", "valeur_injectee"])
        self.file_anomalies = []      # (fichier, type, détail)
        self.schema_changes = []  # (date_effet, table, type, détail)
        self.volumes = {}         # table -> nb lignes écrites
        # Pannes de fichier PRÉVUES à l'avance : { (table, nom de fichier): type de panne }. Remplie par generate.py.
        self.planned_file_errors = {}

    # Aide : transforme un chemin complet en chemin relatif au dossier de sortie (pour la vérité terrain).
    def relative_path(self, path):
        # Calcul du chemin relatif ; on force des "/" pour avoir le même format partout.
        return os.path.relpath(path, self.out).replace(os.sep, "/")

    # ------------------------------------------------------------------ CSV Oracle
    # FONCTION CLÉ : écrit UNE table pour UN mois en CSV. Appelée des centaines de fois par generate.py.
    # columns = ordre de colonnes imposé (cas de TRAC réordonnée) ; inject = abîmer ou non ; extra_cols = colonnes ajoutées (CO2_REEL_KG).
    def write_table(self, table, rows, path, columns=None, inject=True, extra_cols=None):
        if not rows:
            return
        # Liste des colonnes à écrire : celles imposées, sinon toutes celles de la table dans l'ordre de la base.
        column_names = list(columns or self.schema[table].colnames)
        # Évolution de schéma : on ajoute des colonnes en fin de fichier (ex. CO2_REEL_KG pour VOYA à partir de 2026-03).
        if extra_cols:
            column_names += list(extra_cols)
        # On abîme environ 2 % des lignes (anomalies.py). On récupère les lignes modifiées (rows) et le détail de chaque erreur (anomaly_records).
        rows, anomaly_records = self.injector.inject(table, rows) if inject else (rows, [])
        # Ce fichier doit-il être cassé en entier ? On regarde si une panne a été prévue pour (table, nom de fichier) ; sinon file_anomaly = None.
        file_anomaly = self.planned_file_errors.pop((table, os.path.basename(path)), None)
        # Crée le dossier de la table (oracle_omp/ORTR/, etc.).
        os.makedirs(os.path.dirname(path), exist_ok=True)
        # Valeurs normales : encodage UTF-8, séparateur ";", avec ligne d'en-tête.
        encoding, delimiter, header = "utf-8", ";", True
        # Panne "mauvais encodage" : on écrira en Windows-1252 au lieu d'UTF-8 (les accents seront illisibles pour un lecteur UTF-8).
        if file_anomaly == "WRONG_ENCODING":
            encoding = "cp1252"
        # Panne "mauvais séparateur" : une virgule à la place du point-virgule.
        elif file_anomaly == "WRONG_DELIMITER":
            delimiter = ","
        # Panne "pas d'en-tête" : la première ligne de noms de colonnes sera omise.
        elif file_anomaly == "NO_HEADER":
            header = False
        # Panne "colonne en trop" : on ajoute une colonne inconnue COL_INCONNUE.
        elif file_anomaly == "EXTRA_COLUMN":
            column_names = column_names + ["COL_INCONNUE"]
        # Panne "colonne manquante" : on retire une colonne au hasard (jamais une clé primaire).
        elif file_anomaly == "MISSING_COLUMN":
            dropped_column = self.random_generator.choice([column_name for column_name in column_names if column_name not in self.schema[table].pk])
            column_names = [column_name for column_name in column_names if column_name != dropped_column]
            # Texte explicatif, pour la vérité terrain.
            file_anomaly_detail = f"colonne {dropped_column} absente"
        # Dictionnaire { ligne -> numéro de ligne dans le fichier } : sert à dire, dans la vérité terrain, sur quelle ligne se trouve chaque erreur.
        line_number_by_row_id = {}
        # Ouverture du fichier CSV en écriture avec l'encodage choisi (les caractères non encodables sont remplacés par "?").
        with open(path, "w", newline="", encoding=encoding, errors="replace") as output_file:
            if file_anomaly == "EMPTY_FILE":
                pass
            else:
                # Outil d'écriture CSV avec le bon séparateur ; les textes contenant un ";" sont automatiquement protégés par des guillemets.
                csv_writer = csv.writer(output_file, delimiter=delimiter, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
                if header:
                    csv_writer.writerow(column_names)
                # Pour chaque ligne de données (numérotée à partir de 1)
                for line_number, row in enumerate(rows, 1):
                    # On retient son numéro de ligne (pour la vérité terrain)
                    line_number_by_row_id[id(row)] = line_number
                    # Et on écrit les valeurs de chaque colonne, converties en texte par fmt() ("X" pour la colonne parasite).
                    csv_writer.writerow([("X" if column_name == "COL_INCONNUE" else format_value(row.get(column_name))) for column_name in column_names])
        # Panne "dernière ligne tronquée" : simule un transfert interrompu.
        if file_anomaly == "TRUNCATED_LAST_LINE":
            with open(path, "rb+") as output_file:
                output_file.seek(0, 2)
                file_size = output_file.tell()
                # On coupe les 37 derniers octets : la dernière ligne est incomplète.
                output_file.truncate(max(0, file_size - 37))
        # Si ce fichier a été cassé volontairement
        if file_anomaly:
            anomaly_detail = {"EXTRA_COLUMN": "colonne COL_INCONNUE en trop", "WRONG_ENCODING": "fichier encodé en Windows-1252 au lieu d'UTF-8",
                              "WRONG_DELIMITER": "séparateur ',' au lieu de ';'", "NO_HEADER": "ligne d'en-tête absente",
                              "EMPTY_FILE": f"fichier vide (0 octet) au lieu de {len(rows)} lignes",
                              "TRUNCATED_LAST_LINE": "dernière ligne tronquée (transfert interrompu)"}.get(file_anomaly) or file_anomaly_detail
            # Et on la note dans la liste des fichiers cassés (écrite en fin de génération dans anomalies_fichiers.csv).
            self.file_anomalies.append((self.relative_path(path), file_anomaly, anomaly_detail))
        if file_anomaly != "EMPTY_FILE":
            # Chemin relatif du fichier (pour la vérité terrain).
            relative_file_path = self.relative_path(path)
            # Pour chaque anomalie injectée dans ce fichier
            for row, anomaly_record in anomaly_records:
                # On écrit une ligne dans la vérité terrain : fichier, n° de ligne, table, clé, colonne, type d'anomalie, valeur d'origine, valeur injectée.
                self.ground_truth_writer.writerow([relative_file_path, line_number_by_row_id.get(id(row), ""), anomaly_record["table"], anomaly_record["pk"], anomaly_record["column"], anomaly_record["anomaly_type"],
                                                   anomaly_record["original_value"], anomaly_record["injected_value"]])
        self.volumes[table] = self.volumes.get(table, 0) + len(rows)

    # ------------------------------------------------------------------ JSON (API paginée)
    # Écrit les données de type "API REST" (table VOYA_PB) : des pages JSON, comme une API paginée (page_001.json, page_002.json...).
    def write_api(self, table, rows, folder, page_size=200):
        if not rows:
            return
        # Même mécanisme d'anomalies que pour les CSV.
        rows, anomaly_records = self.injector.inject(table, rows)
        os.makedirs(folder, exist_ok=True)
        pages = [rows[start_index:start_index + page_size] for start_index in range(0, len(rows), page_size)]
        # line_number_by_row_id retient la position de chaque ligne (page, rang) pour la vérité terrain.
        position_by_row_id, files = {}, {}
        for page_number, chunk in enumerate(pages, 1):
            page_file_name = f"page_{page_number:03d}.json"
            items = []
            for item_number, row in enumerate(chunk, 1):
                item = {}
                for column_name in self.schema[table].colnames:
                    value = row.get(column_name)
                    # Les dates doivent être au format ISO 8601 avec l'heure (convention JSON des API)
                    if isinstance(value, date):
                        # On les convertit : 2024-03-15 devient "2024-03-15T00:00:00".
                        value = datetime(value.year, value.month, value.day).isoformat()
                    # Les clés JSON sont en minuscules (convention d'API) ; une valeur vide devient null.
                    item[column_name.lower()] = value
                items.append(item)
                position_by_row_id[id(row)] = (page_file_name, item_number)
            # Enveloppe de la page, comme dans une vraie API paginée : numéro de page, taille, total d'éléments, total de pages, lien vers la page suivante, et la liste "items".
            body = {"page": page_number, "page_size": page_size, "total_items": len(rows), "total_pages": len(pages),
                    "next": f"page_{page_number + 1:03d}.json" if page_number < len(pages) else None, "items": items}
            with open(os.path.join(folder, page_file_name), "w", encoding="utf-8") as json_file:
                json.dump(body, json_file, ensure_ascii=False, indent=1)
        # Une fois toutes les pages écrites : pour chaque anomalie injectée dans l'API
        for row, anomaly_record in anomaly_records:
            # On retrouve la page et le rang de la ligne concernée
            page_file_name, item_number = position_by_row_id.get(id(row), ("", ""))
            # Et on les consigne dans la vérité terrain.
            self.ground_truth_writer.writerow([self.relative_path(os.path.join(folder, page_file_name)), f"item {item_number}", anomaly_record["table"], anomaly_record["pk"], anomaly_record["column"],
                                               anomaly_record["anomaly_type"], anomaly_record["original_value"], anomaly_record["injected_value"]])
        self.volumes[table] = self.volumes.get(table, 0) + len(rows)

    # ------------------------------------------------------------------ fin
    # À appeler tout à la fin : ferme le fichier d'anomalies et écrit les trois derniers fichiers de la vérité terrain.
    def close(self):
        # Ferme anomalies_lignes.csv (et vide les données en attente sur le disque).
        self.ground_truth_file.close()
        # Fichier 1 : la liste des fichiers cassés en entier.
        with open(os.path.join(self.ground_truth_dir, "anomalies_fichiers.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["fichier", "type_anomalie", "detail"])
            # Une ligne par fichier cassé.
            csv_writer.writerows(self.file_anomalies)
        # Fichier 2 : les évolutions de schéma volontaires (nouvelle colonne, colonnes réordonnées).
        with open(os.path.join(self.ground_truth_dir, "evolutions_schema.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["date_effet", "table", "type", "detail"])
            # Une ligne par évolution.
            csv_writer.writerows(self.schema_changes)
        # Fichier 3 : le nombre de lignes écrites par table (pour contrôler que le pipeline n'en perd pas).
        with open(os.path.join(self.ground_truth_dir, "volumes.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["table", "lignes"])
            csv_writer.writerows(sorted(self.volumes.items()))
