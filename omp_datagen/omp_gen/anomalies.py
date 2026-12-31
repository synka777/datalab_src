# ============================================================================
# FICHIER : anomalies.py  -  L'ABÎMEUR DE DONNÉES
# ----------------------------------------------------------------------------
# Rôle dans le projet : des données parfaites ne permettraient pas de démontrer un pipeline de
# qualité de données. Ce fichier prend des lignes PROPRES et en abîme environ 2 %, de 12 façons
# différentes (champ vide, doublon, date au mauvais format, clé orpheline...).
# Pour chaque erreur il renvoie aussi une fiche (table, clé, colonne, type, valeur d'origine,
# valeur injectée) : writers.py la range dans _verite_terrain/. C'est le "corrigé" qui permet de
# vérifier que le pipeline détecte bien ce qu'on a cassé.
# ============================================================================

"""Injection d'anomalies de qualité de données, toutes tracées dans une "vérité terrain".

Types de lignes corrompues (environ `error_rate` des lignes) :
  MISSING_VALUE      valeur obligatoire vide (NOT NULL ou clé métier)
  DUPLICATE_EXACT    ligne dupliquée à l'identique dans le même fichier
  DUPLICATE_KEY      même clé primaire, valeurs différentes
  ORPHAN_FK          clé étrangère qui ne pointe sur rien
  DATE_FORMAT        date au mauvais format (JJ/MM/AAAA, AAAAMMJJ, JJ-MON-AA)
  NUMBER_FORMAT      nombre avec virgule décimale, espace de milliers ou unité collée
  OUT_OF_RANGE       valeur aberrante (montant x1000, km 99999, heure 27h, date 1900/2099, quantité négative)
  INCONSISTENT       incohérence entre colonnes (livraison avant chargement, TTC < HT...)
  WHITESPACE_CASE    espaces parasites / casse incohérente sur un code
  TOO_LONG           valeur plus longue que la colonne Oracle
  ENCODING           texte mal encodé (mojibake UTF-8 lu en latin-1)
  UNIT_VARIANT       unité non normalisée (T, TONNES, m3...)
"""
# Type date (pour reconnaître les colonnes de dates).
from datetime import date

# fmt() convertit une valeur en texte, comme dans le CSV : on s'en sert pour noter "valeur d'origine" et "valeur injectée".
from .values import format_value

# Pour chaque table : les colonnes qui sont des CLÉS MÉTIER vers une autre table (client, commande, séquence...).
# Ce sont les colonnes qu'on peut rendre "orphelines" (clé qui ne pointe sur rien) avec l'anomalie ORPHAN_FK.
BUSINESS_FK = {
    "ORTR": ["CLT", "ACTI", "EAN", "PRST", "AGCE"], "OTTP": ["ORTR", "COND1"],
    "VOYA": ["ORTR", "COND1", "SEQC1", "SEQC2"], "SEQC": ["OTTP", "VOYA"],
    "TAXD": ["ORTR", "TAXE"], "TAXE": ["CLT", "FAC_CLT"], "VOYA_PB": ["VOYA", "AGEN"], "OTSU": ["CLT"],
    "CLTS": ["ACOM", "RGT_CLT"], "AGEN": ["AGCE_DEF"], "PRST": ["ACTI"],
}
# Colonnes qui doivent être obligatoirement remplies d'un point de vue MÉTIER, même si Oracle les autorise vides
# (client d'une commande, montant d'une ligne de facture...). On peut les effacer avec MISSING_VALUE.
REQUIRED_EXTRA = {"ORTR": ["CLT", "DTDOSI", "ACTI", "AGCE"], "VOYA": ["ORTR"], "OTTP": ["ORTR"], "TAXD": ["MTHT"],
                  "TAXE": ["CLT", "MTNET"], "CLTS": ["ENS1"], "AGEN": ["NOM"], "SEQC": ["OTTP"]}
# Paires de colonnes qui doivent respecter un ordre logique. (colonne à corriger, colonne de référence, décalage).
# Ex. ("DTCD1", "DTCE1", -3) : la date de livraison est mise 3 jours AVANT la date de chargement (impossible).
INCONSISTENT = {
    "ORTR": [("DTCD1", "DTCE1", -3)], "SEQC": [("DTR2", "DTR1", -2)], "VOYA": [("DT2", "DT1", -1)],
    "OTTP": [("DTR2", "DTR1", -2)], "AGEN": [("DTFIN", "DTDEB", -100)], "TAXE": [("MTTTC", "MTNET", 0.5)],
}
# Pour chaque table, les colonnes qu'on peut rendre "aberrantes" (montant x1000, kilométrage 99 999, date en 1900 ou 2099...).
OUT_OF_RANGE = {
    "ORTR": ["MTNET", "KMSTA", "DTDOSI"], "VOYA": ["KMS", "MTNET", "DT1"], "OTTP": ["KMS", "MTNET"],
    "SEQC": ["HR1", "HC1", "DTR1"], "TAXD": ["QTE", "PU", "MTHT"], "TAXE": ["MTNET"], "AGEN": ["DTN"],
}
# Tables où l'on peut modifier l'unité (colonne UNITE).
UNIT_COLS = {"TAXD": "UNITE", "PROD": "UNITE"}
# Écritures "sales" d'une même unité : TO (tonne) devient "T", "TONNES", "to"... M3 devient "m3", "M³"
UNIT_VARIANTS = {"TO": ["T", "TONNES", "to", "Tonne"], "M3": ["m3", "M³", "MC"], "PA": ["PAL", "pal", "PALETTES"],
                 "HE": ["H", "HEURE", "hr"], "FO": ["FORFAIT", "F"]}
# Poids de tirage de chaque type d'anomalie : plus le chiffre est grand, plus l'anomalie est fréquente.
# Dates mal formatées et valeurs manquantes sont les plus courantes (15), l'encodage et les unités les plus rares (3).
WEIGHTS = {"MISSING_VALUE": 15, "DUPLICATE_EXACT": 9, "DUPLICATE_KEY": 6, "ORPHAN_FK": 12, "DATE_FORMAT": 15,
           "NUMBER_FORMAT": 10, "OUT_OF_RANGE": 10, "INCONSISTENT": 6, "WHITESPACE_CASE": 8, "TOO_LONG": 3,
           "ENCODING": 3, "UNIT_VARIANT": 3}
# petits référentiels de codes : on n'y efface jamais la clé (sinon des milliers de faits deviennent orphelins)
# Petits référentiels de codes (produits, activités...) : on n'efface JAMAIS leur clé, sinon des milliers de lignes de faits deviendraient orphelines d'un seul coup.
SMALL_REF = {"PROD", "ACTI", "PRST"}
# Colonnes d'identifiants techniques : on ne les modifie pas avec DUPLICATE_KEY (sinon on créerait de fausses clés différentes).
ID_LIKE = {"ORTR", "OT", "OTTP", "VOYA", "SEQC", "TAXE", "TAXD", "TAFE", "FAC", "OTP", "OTS", "OTAP", "ID"}
# Abréviations anglaises des mois, pour fabriquer des dates du type 15-MAR-24.
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


# Écrit une date au MAUVAIS format (que le pipeline devra reconnaître et normaliser).
def _bad_date(random_generator, valid_date):
    # Choisit au hasard parmi : 15/03/2024, 20240315, 15-MAR-24, 15.03.2024, ou ISO avec heure 2024-03-15T00:00:00.
    return random_generator.choice([valid_date.strftime("%d/%m/%Y"), valid_date.strftime("%Y%m%d"), f"{valid_date.day:02d}-{MONTHS[valid_date.month - 1]}-{valid_date.year % 100:02d}",
                                    valid_date.strftime("%d.%m.%Y"), valid_date.strftime("%Y-%m-%dT00:00:00")])


# Écrit un nombre au MAUVAIS format (virgule décimale, espaces, unité collée).
def _bad_number(random_generator, value):
    # Le nombre avec 2 décimales, par exemple "1234.56".
    text = f"{value:.2f}"
    # Partie entière ("1234") et partie décimale ("56").
    integer_part, decimal_part = text.split(".")
    if abs(value) >= 1000 and random_generator.random() < .5:
        # On ajoute un espace comme séparateur de milliers : "1 234".
        integer_part = f"{int(integer_part):,}".replace(",", " ")
    # Au hasard : "1 234,56" (virgule, deux fois plus probable), "1234.56 EUR", "1 234,56€", ou " 1234.56 " (espaces parasites).
    return random_generator.choice([f"{integer_part},{decimal_part}", f"{integer_part},{decimal_part}", f"{text} EUR", f"{integer_part},{decimal_part}€", f" {text} "])


# L'objet qui abîme les données. Créé une fois par generate.py, utilisé par writers.py à chaque écriture.
class Injector:
    # Constructeur : plan des tables, hasard, taux d'anomalies (0,02).
    def __init__(self, schema, random_generator, error_rate):
        self.schema, self.random_generator, self.error_rate = schema, random_generator, error_rate

    # FONCTION PRINCIPALE : prend les lignes d'une table et renvoie (lignes abîmées, liste des fiches d'anomalies).
    def inject(self, table, rows):
        """Retourne (rows_finales, [(row, enregistrement_anomalie)])."""
        random_generator, table_schema = self.random_generator, self.schema[table]
        # On travaille sur des COPIES des lignes : les lignes d'origine ne sont jamais modifiées.
        rows = [dict(row) for row in rows]
        row_count = len(rows)
        if not row_count:
            return rows, []
        # Combien de lignes abîmer ? Environ 2 % de row_count. Petit fichier : tirage ligne par ligne ; gros fichier : approximation par une loi normale (plus rapide).
        anomaly_count = sum(1 for _ in range(row_count) if random_generator.random() < self.error_rate) if row_count < 200 else max(0, round(random_generator.gauss(row_count * self.error_rate, (row_count * self.error_rate) ** .5)))
        anomaly_count = min(anomaly_count, row_count)
        # anomaly_records = fiches d'anomalies ; rows_to_insert = lignes supplémentaires à insérer (les doublons).
        anomaly_records, rows_to_insert = [], []
        # On tire anomaly_count positions DISTINCTES au hasard : ce sont les lignes à abîmer.
        for row_index in random_generator.sample(range(row_count), anomaly_count):
            row = rows[row_index]
            primary_key = "|".join(format_value(row.get(pk_column)) for pk_column in table_schema.pk)       # clé AVANT altération
            for _ in range(4):  # quelques essais si le type tiré n'est pas applicable à la ligne
                # Tirage du type d'anomalie, pondéré par WEIGHTS.
                anomaly_type = random_generator.choices(list(WEIGHTS), list(WEIGHTS.values()))[0]
                # On tente d'appliquer l'anomalie. Renvoie None si impossible, sinon (colonne, valeur avant, valeur après, nouvelle ligne éventuelle).
                result = self._apply(table_schema, table, row, anomaly_type)
                # Si l'anomalie a pu être appliquée
                if result:
                    column_name, before, after, new_row = result
                    if new_row is not None:
                        # On la garde à part pour l'insérer plus bas dans le fichier
                        rows_to_insert.append((row_index, new_row))
                        # Et la fiche d'anomalie est attachée à cette nouvelle ligne.
                        anomaly_records.append((new_row, {"table": table, "pk": primary_key, "column": column_name, "anomaly_type": anomaly_type,
                                               "original_value": before, "injected_value": after}))
                    else:
                        # La fiche d'anomalie est attachée à la ligne modifiée.
                        anomaly_records.append((row, {"table": table, "pk": primary_key, "column": column_name, "anomaly_type": anomaly_type,
                                                      "original_value": before, "injected_value": after}))
                    break
        for row_index, duplicate_row in sorted(rows_to_insert, key=lambda item: -item[0]):          # doublon placé plus loin dans le fichier
            # Position d'insertion : entre 1 et 51 lignes après l'original (le doublon n'est pas toujours collé à l'original).
            insert_position = min(len(rows), row_index + 1 + random_generator.randint(0, 50))
            rows.insert(insert_position, duplicate_row)
        return rows, anomaly_records

    # Applique UN type d'anomalie à UNE ligne. Renvoie None si le type ne s'applique pas à cette ligne.
    def _apply(self, table_schema, table, row, anomaly_type):
        random_generator = self.random_generator
        columns = table_schema.columns
        # ANOMALIE 1 - valeur manquante : on efface une colonne obligatoire.
        if anomaly_type == "MISSING_VALUE":
            # Colonnes candidates : obligatoires (NOT NULL) ou obligatoires côté métier, actuellement remplies, et jamais la clé d'un petit référentiel.
            candidates = [column.name for column in columns if (not column.nullable or column.name in REQUIRED_EXTRA.get(table, [])) and row.get(column.name) not in (None, "")
                          and not (table in SMALL_REF and column.name in table_schema.pk)]
            if not candidates:
                # Anomalie impossible sur cette ligne.
                return None
            column_name = random_generator.choice(candidates)
            before = format_value(row[column_name])
            row[column_name] = None
            # Résultat : colonne touchée, valeur avant, valeur après (vide), pas de nouvelle ligne.
            return column_name, before, "", None
        # ANOMALIE 2 - doublon exact : la même ligne apparaît deux fois.
        if anomaly_type == "DUPLICATE_EXACT":
            # "*" = toute la ligne. On renvoie une copie de la ligne, qui sera insérée plus loin.
            return "*", "", "ligne dupliquée", dict(row)
        # ANOMALIE 3 - même clé primaire mais valeurs différentes : un vrai conflit de données.
        if anomaly_type == "DUPLICATE_KEY":
            # Colonnes candidates : ni clés, ni identifiants, de type nombre ou texte, avec une valeur.
            candidates = [column.name for column in columns if column.name not in table_schema.pk and row.get(column.name) is not None and column.dtype in ("NUMBER", "VARCHAR2")
                          and column.name not in table_schema.fks and column.name not in BUSINESS_FK.get(table, []) and column.name not in ID_LIKE]
            if not candidates:
                return None
            duplicate_row = dict(row)
            column_name = random_generator.choice(candidates)
            original_value = duplicate_row[column_name]
            # Nombre : multiplié par un facteur de 0,5 à 1,5. Texte : on ajoute un "X" à la fin.
            duplicate_row[column_name] = (round(original_value * random_generator.uniform(.5, 1.5), 2) if isinstance(original_value, (int, float)) and not isinstance(original_value, bool) else f"{original_value}X"[:table_schema.col(column_name).length or 1])
            return column_name, format_value(original_value), format_value(duplicate_row[column_name]), duplicate_row
        # ANOMALIE 4 - clé orpheline : une clé étrangère qui ne pointe sur rien.
        if anomaly_type == "ORPHAN_FK":
            # Colonnes candidates : les clés métier de la table qui ont une valeur.
            candidates = [column_name for column_name in BUSINESS_FK.get(table, []) if row.get(column_name) not in (None, "")]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # Nombre : on ajoute 90 millions (valeur inexistante). Texte : on préfixe un "Z" (ex. ZC10234). Sinon : 999999.
            row[column_name] = original_value + 90_000_000 if isinstance(original_value, int) else (f"Z{original_value}"[:max(table_schema.col(column_name).length, 2)] if table_schema.col(column_name).dtype == "VARCHAR2" else 999999)
            return column_name, format_value(original_value), format_value(row[column_name]), None
        # ANOMALIE 5 - date au mauvais format.
        if anomaly_type == "DATE_FORMAT":
            # Colonnes de type DATE dont la valeur est bien une date.
            candidates = [column.name for column in columns if column.dtype == "DATE" and isinstance(row.get(column.name), date)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # Remplacée par un texte mal formaté (15/03/2024, 20240315...).
            row[column_name] = _bad_date(random_generator, original_value)
            return column_name, format_value(original_value), row[column_name], None
        # ANOMALIE 6 - nombre au mauvais format.
        if anomaly_type == "NUMBER_FORMAT":
            # Colonnes numériques à virgule (hors clés primaires).
            candidates = [column.name for column in columns if column.dtype == "NUMBER" and isinstance(row.get(column.name), float) and column.name not in table_schema.pk]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # Remplacé par un texte du type "1 234,56" ou "823.43 EUR".
            row[column_name] = _bad_number(random_generator, original_value)
            return column_name, format_value(original_value), row[column_name], None
        # ANOMALIE 7 - valeur aberrante.
        if anomaly_type == "OUT_OF_RANGE":
            # Colonnes candidates : celles listées dans OUT_OF_RANGE pour cette table, avec une valeur non textuelle.
            candidates = [column_name for column_name in OUT_OF_RANGE.get(table, []) if row.get(column_name) is not None and not isinstance(row.get(column_name), str)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # Date : remplacée par 1900-01-01, 2099-12-31 ou 1970-01-01.
            if isinstance(original_value, date):
                row[column_name] = random_generator.choice([date(1900, 1, 1), date(2099, 12, 31), date(1970, 1, 1)])
            # Heure : remplacée par 27,5 (impossible), -3 ou 99.
            elif column_name in ("HR1", "HC1"):
                row[column_name] = random_generator.choice([27.5, -3.0, 99.0])
            elif column_name in ("KMS", "KMSTA"):
                row[column_name] = random_generator.choice([99999, 0, -120])
            # Taux de répartition : 250 % ou -10 %.
            elif column_name == "TAUX_RP":
                row[column_name] = random_generator.choice([250.0, -10.0])
            else:
                # Multiplié par 1000, rendu négatif, ou mis à zéro.
                row[column_name] = random_generator.choice([round(original_value * 1000, 2), -abs(original_value) if original_value else -1.0, 0.0])
            return column_name, format_value(original_value), format_value(row[column_name]), None
        # ANOMALIE 8 - incohérence entre deux colonnes.
        if anomaly_type == "INCONSISTENT":
            for target_column, reference_column, delta in INCONSISTENT.get(table, []):
                # Valeur de la colonne à corriger (target_column) et de la colonne de référence (reference_column).
                target_value, reference_value = row.get(target_column), row.get(reference_column)
                if isinstance(reference_value, date) and isinstance(target_value, date):
                    from datetime import timedelta
                    # On place la date target_column quelques jours avant la date reference_column (ex. livraison avant chargement).
                    row[target_column] = reference_value + timedelta(days=delta)
                    return target_column, format_value(target_value), format_value(row[target_column]), None
                if isinstance(reference_value, float) and isinstance(target_value, float):
                    # On met target_column à une fraction de reference_column (ex. TTC = 50 % du net : impossible).
                    row[target_column] = round(reference_value * delta, 2)
                    return target_column, format_value(target_value), format_value(row[target_column]), None
            # Aucune paire utilisable sur cette ligne : impossible.
            return None
        # ANOMALIE 9 - espaces parasites ou casse incohérente sur un code.
        if anomaly_type == "WHITESPACE_CASE":
            # Colonnes texte courtes (ou clés) contenant autre chose que des espaces.
            candidates = [column.name for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and row[column.name].strip()
                          and (column.name in table_schema.pk or column.name in BUSINESS_FK.get(table, []) or column.length <= 12)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # Variantes : espace devant, deux espaces derrière, minuscules, minuscules entourées d'espaces, ou "Casse Titre".
            row[column_name] = random_generator.choice([f" {original_value}", f"{original_value}  ", original_value.lower(), f" {original_value.lower()} ", original_value.title()])
            if row[column_name] == original_value:
                # On force un espace devant pour garantir une vraie différence.
                row[column_name] = f" {original_value}"
            return column_name, original_value, row[column_name], None
        # ANOMALIE 10 - valeur plus longue que la colonne Oracle (elle serait refusée par la vraie base).
        if anomaly_type == "TOO_LONG":
            # Colonnes texte de 3 à 40 caractères, hors clé primaire.
            candidates = [column for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and 3 <= column.length <= 40
                          and column.name not in table_schema.pk]
            if not candidates:
                return None
            column = random_generator.choice(candidates)
            original_value = row[column.name]
            # On rallonge le texte pour dépasser la longueur autorisée de 5 à 30 caractères.
            row[column.name] = (original_value + " - VALEUR TROP LONGUE POUR LA COLONNE " * 3)[:column.length + random_generator.randint(5, 30)]
            return column.name, original_value, row[column.name], None
        # ANOMALIE 11 - texte mal encodé ("mojibake" : é devient Ã©).
        if anomaly_type == "ENCODING":
            # Colonnes texte assez longues (plus de 20 caractères) contenant du texte de plus de 6 caractères, hors clé primaire.
            candidates = [column.name for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and len(row[column.name]) > 6
                          and column.length > 20 and column.name not in table_schema.pk]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            # On remplace un E par "Ã©" et un A par "Ã " pour simuler un mauvais décodage UTF-8 lu en latin-1.
            row[column_name] = (original_value.replace("E", "Ã©", 1).replace("A", "Ã ", 1) if "E" in original_value or "A" in original_value else original_value + " Ã©")
            return column_name, original_value, row[column_name], None
        # ANOMALIE 12 - unité non normalisée.
        if anomaly_type == "UNIT_VARIANT":
            # Colonne d'unité de cette table (None si elle n'en a pas).
            column_name = UNIT_COLS.get(table)
            if not column_name or row.get(column_name) not in UNIT_VARIANTS:
                return None
            original_value = row[column_name]
            # Remplacée par une variante sale (ex. "TONNES").
            row[column_name] = random_generator.choice(UNIT_VARIANTS[original_value])
            return column_name, original_value, row[column_name], None
        return None
