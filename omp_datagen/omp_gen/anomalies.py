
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
from datetime import date

from .values import format_value

BUSINESS_FK = {
    "ORTR": ["CLT", "ACTI", "EAN", "PRST", "AGCE"], "OTTP": ["ORTR", "COND1"],
    "VOYA": ["ORTR", "COND1", "SEQC1", "SEQC2"], "SEQC": ["OTTP", "VOYA"],
    "TAXD": ["ORTR", "TAXE"], "TAXE": ["CLT", "FAC_CLT"], "VOYA_PB": ["VOYA", "AGEN"], "OTSU": ["CLT"],
    "CLTS": ["ACOM", "RGT_CLT"], "AGEN": ["AGCE_DEF"], "PRST": ["ACTI"],
}
REQUIRED_EXTRA = {"ORTR": ["CLT", "DTDOSI", "ACTI", "AGCE"], "VOYA": ["ORTR"], "OTTP": ["ORTR"], "TAXD": ["MTHT"],
                  "TAXE": ["CLT", "MTNET"], "CLTS": ["ENS1"], "AGEN": ["NOM"], "SEQC": ["OTTP"]}
INCONSISTENT = {
    "ORTR": [("DTCD1", "DTCE1", -3)], "SEQC": [("DTR2", "DTR1", -2)], "VOYA": [("DT2", "DT1", -1)],
    "OTTP": [("DTR2", "DTR1", -2)], "AGEN": [("DTFIN", "DTDEB", -100)], "TAXE": [("MTTTC", "MTNET", 0.5)],
}
OUT_OF_RANGE = {
    "ORTR": ["MTNET", "KMSTA", "DTDOSI"], "VOYA": ["KMS", "MTNET", "DT1"], "OTTP": ["KMS", "MTNET"],
    "SEQC": ["HR1", "HC1", "DTR1"], "TAXD": ["QTE", "PU", "MTHT"], "TAXE": ["MTNET"], "AGEN": ["DTN"],
}
UNIT_COLS = {"TAXD": "UNITE", "PROD": "UNITE"}
UNIT_VARIANTS = {"TO": ["T", "TONNES", "to", "Tonne"], "M3": ["m3", "M³", "MC"], "PA": ["PAL", "pal", "PALETTES"],
                 "HE": ["H", "HEURE", "hr"], "FO": ["FORFAIT", "F"]}
WEIGHTS = {"MISSING_VALUE": 15, "DUPLICATE_EXACT": 9, "DUPLICATE_KEY": 6, "ORPHAN_FK": 12, "DATE_FORMAT": 15,
           "NUMBER_FORMAT": 10, "OUT_OF_RANGE": 10, "INCONSISTENT": 6, "WHITESPACE_CASE": 8, "TOO_LONG": 3,
           "ENCODING": 3, "UNIT_VARIANT": 3}
SMALL_REF = {"PROD", "ACTI", "PRST"}
ID_LIKE = {"ORTR", "OT", "OTTP", "VOYA", "SEQC", "TAXE", "TAXD", "TAFE", "FAC", "OTP", "OTS", "OTAP", "ID"}
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def _bad_date(random_generator, valid_date):
    return random_generator.choice([valid_date.strftime("%d/%m/%Y"), valid_date.strftime("%Y%m%d"), f"{valid_date.day:02d}-{MONTHS[valid_date.month - 1]}-{valid_date.year % 100:02d}",
                                    valid_date.strftime("%d.%m.%Y"), valid_date.strftime("%Y-%m-%dT00:00:00")])


def _bad_number(random_generator, value):
    text = f"{value:.2f}"
    integer_part, decimal_part = text.split(".")
    if abs(value) >= 1000 and random_generator.random() < .5:
        integer_part = f"{int(integer_part):,}".replace(",", " ")
    return random_generator.choice([f"{integer_part},{decimal_part}", f"{integer_part},{decimal_part}", f"{text} EUR", f"{integer_part},{decimal_part}€", f" {text} "])


class Injector:
    def __init__(self, schema, random_generator, error_rate):
        self.schema, self.random_generator, self.error_rate = schema, random_generator, error_rate

    def inject(self, table, rows):
        """Retourne (rows_finales, [(row, enregistrement_anomalie)])."""
        random_generator, table_schema = self.random_generator, self.schema[table]
        rows = [dict(row) for row in rows]
        row_count = len(rows)
        if not row_count:
            return rows, []
        anomaly_count = sum(1 for _ in range(row_count) if random_generator.random() < self.error_rate) if row_count < 200 else max(0, round(random_generator.gauss(row_count * self.error_rate, (row_count * self.error_rate) ** .5)))
        anomaly_count = min(anomaly_count, row_count)
        anomaly_records, rows_to_insert = [], []
        for row_index in random_generator.sample(range(row_count), anomaly_count):
            row = rows[row_index]
            primary_key = "|".join(format_value(row.get(pk_column)) for pk_column in table_schema.pk)       # clé AVANT altération
            for _ in range(4):  # quelques essais si le type tiré n'est pas applicable à la ligne
                anomaly_type = random_generator.choices(list(WEIGHTS), list(WEIGHTS.values()))[0]
                result = self._apply(table_schema, table, row, anomaly_type)
                if result:
                    column_name, before, after, new_row = result
                    if new_row is not None:
                        rows_to_insert.append((row_index, new_row))
                        anomaly_records.append((new_row, {"table": table, "pk": primary_key, "column": column_name, "anomaly_type": anomaly_type,
                                               "original_value": before, "injected_value": after}))
                    else:
                        anomaly_records.append((row, {"table": table, "pk": primary_key, "column": column_name, "anomaly_type": anomaly_type,
                                                      "original_value": before, "injected_value": after}))
                    break
        for row_index, duplicate_row in sorted(rows_to_insert, key=lambda item: -item[0]):          # doublon placé plus loin dans le fichier
            insert_position = min(len(rows), row_index + 1 + random_generator.randint(0, 50))
            rows.insert(insert_position, duplicate_row)
        return rows, anomaly_records

    def _apply(self, table_schema, table, row, anomaly_type):
        random_generator = self.random_generator
        columns = table_schema.columns
        if anomaly_type == "MISSING_VALUE":
            candidates = [column.name for column in columns if (not column.nullable or column.name in REQUIRED_EXTRA.get(table, [])) and row.get(column.name) not in (None, "")
                          and not (table in SMALL_REF and column.name in table_schema.pk)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            before = format_value(row[column_name])
            row[column_name] = None
            return column_name, before, "", None
        if anomaly_type == "DUPLICATE_EXACT":
            return "*", "", "ligne dupliquée", dict(row)
        if anomaly_type == "DUPLICATE_KEY":
            candidates = [column.name for column in columns if column.name not in table_schema.pk and row.get(column.name) is not None and column.dtype in ("NUMBER", "VARCHAR2")
                          and column.name not in table_schema.fks and column.name not in BUSINESS_FK.get(table, []) and column.name not in ID_LIKE]
            if not candidates:
                return None
            duplicate_row = dict(row)
            column_name = random_generator.choice(candidates)
            original_value = duplicate_row[column_name]
            duplicate_row[column_name] = (round(original_value * random_generator.uniform(.5, 1.5), 2) if isinstance(original_value, (int, float)) and not isinstance(original_value, bool) else f"{original_value}X"[:table_schema.col(column_name).length or 1])
            return column_name, format_value(original_value), format_value(duplicate_row[column_name]), duplicate_row
        if anomaly_type == "ORPHAN_FK":
            candidates = [column_name for column_name in BUSINESS_FK.get(table, []) if row.get(column_name) not in (None, "")]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            row[column_name] = original_value + 90_000_000 if isinstance(original_value, int) else (f"Z{original_value}"[:max(table_schema.col(column_name).length, 2)] if table_schema.col(column_name).dtype == "VARCHAR2" else 999999)
            return column_name, format_value(original_value), format_value(row[column_name]), None
        if anomaly_type == "DATE_FORMAT":
            candidates = [column.name for column in columns if column.dtype == "DATE" and isinstance(row.get(column.name), date)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            row[column_name] = _bad_date(random_generator, original_value)
            return column_name, format_value(original_value), row[column_name], None
        if anomaly_type == "NUMBER_FORMAT":
            candidates = [column.name for column in columns if column.dtype == "NUMBER" and isinstance(row.get(column.name), float) and column.name not in table_schema.pk]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            row[column_name] = _bad_number(random_generator, original_value)
            return column_name, format_value(original_value), row[column_name], None
        if anomaly_type == "OUT_OF_RANGE":
            candidates = [column_name for column_name in OUT_OF_RANGE.get(table, []) if row.get(column_name) is not None and not isinstance(row.get(column_name), str)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            if isinstance(original_value, date):
                row[column_name] = random_generator.choice([date(1900, 1, 1), date(2099, 12, 31), date(1970, 1, 1)])
            elif column_name in ("HR1", "HC1"):
                row[column_name] = random_generator.choice([27.5, -3.0, 99.0])
            elif column_name in ("KMS", "KMSTA"):
                row[column_name] = random_generator.choice([99999, 0, -120])
            elif column_name == "TAUX_RP":
                row[column_name] = random_generator.choice([250.0, -10.0])
            else:
                row[column_name] = random_generator.choice([round(original_value * 1000, 2), -abs(original_value) if original_value else -1.0, 0.0])
            return column_name, format_value(original_value), format_value(row[column_name]), None
        if anomaly_type == "INCONSISTENT":
            for target_column, reference_column, delta in INCONSISTENT.get(table, []):
                target_value, reference_value = row.get(target_column), row.get(reference_column)
                if isinstance(reference_value, date) and isinstance(target_value, date):
                    from datetime import timedelta
                    row[target_column] = reference_value + timedelta(days=delta)
                    return target_column, format_value(target_value), format_value(row[target_column]), None
                if isinstance(reference_value, float) and isinstance(target_value, float):
                    row[target_column] = round(reference_value * delta, 2)
                    return target_column, format_value(target_value), format_value(row[target_column]), None
            return None
        if anomaly_type == "WHITESPACE_CASE":
            candidates = [column.name for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and row[column.name].strip()
                          and (column.name in table_schema.pk or column.name in BUSINESS_FK.get(table, []) or column.length <= 12)]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            row[column_name] = random_generator.choice([f" {original_value}", f"{original_value}  ", original_value.lower(), f" {original_value.lower()} ", original_value.title()])
            if row[column_name] == original_value:
                row[column_name] = f" {original_value}"
            return column_name, original_value, row[column_name], None
        if anomaly_type == "TOO_LONG":
            candidates = [column for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and 3 <= column.length <= 40
                          and column.name not in table_schema.pk]
            if not candidates:
                return None
            column = random_generator.choice(candidates)
            original_value = row[column.name]
            row[column.name] = (original_value + " - VALEUR TROP LONGUE POUR LA COLONNE " * 3)[:column.length + random_generator.randint(5, 30)]
            return column.name, original_value, row[column.name], None
        if anomaly_type == "ENCODING":
            candidates = [column.name for column in columns if column.dtype == "VARCHAR2" and isinstance(row.get(column.name), str) and len(row[column.name]) > 6
                          and column.length > 20 and column.name not in table_schema.pk]
            if not candidates:
                return None
            column_name = random_generator.choice(candidates)
            original_value = row[column_name]
            row[column_name] = (original_value.replace("E", "Ã©", 1).replace("A", "Ã ", 1) if "E" in original_value or "A" in original_value else original_value + " Ã©")
            return column_name, original_value, row[column_name], None
        if anomaly_type == "UNIT_VARIANT":
            column_name = UNIT_COLS.get(table)
            if not column_name or row.get(column_name) not in UNIT_VARIANTS:
                return None
            original_value = row[column_name]
            row[column_name] = random_generator.choice(UNIT_VARIANTS[original_value])
            return column_name, original_value, row[column_name], None
        return None
