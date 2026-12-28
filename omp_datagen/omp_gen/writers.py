
"""Écriture des fichiers (CSV Oracle, JSON "API") + vérité terrain."""
import csv
import json
import os
from datetime import date, datetime

from .values import format_value

FILE_ANOMALIES = ["EXTRA_COLUMN", "MISSING_COLUMN", "TRUNCATED_LAST_LINE", "WRONG_ENCODING",
                  "EMPTY_FILE", "WRONG_DELIMITER", "NO_HEADER"]


class Writer:
    def __init__(self, out, schema, injector, random_generator):
        self.out, self.schema, self.injector, self.random_generator = out, schema, injector, random_generator
        self.ground_truth_dir = os.path.join(out, "_verite_terrain")
        os.makedirs(self.ground_truth_dir, exist_ok=True)
        self.ground_truth_file = open(os.path.join(self.ground_truth_dir, "anomalies_lignes.csv"), "w", newline="", encoding="utf-8")
        self.ground_truth_writer = csv.writer(self.ground_truth_file, delimiter=";")
        self.ground_truth_writer.writerow(["fichier", "ligne", "table", "cle_primaire", "colonne", "type_anomalie", "valeur_origine", "valeur_injectee"])
        self.file_anomalies = []      # (fichier, type, détail)
        self.schema_changes = []  # (date_effet, table, type, détail)
        self.volumes = {}         # table -> nb lignes écrites
        self.planned_file_errors = {}

    def relative_path(self, path):
        return os.path.relpath(path, self.out).replace(os.sep, "/")

    def write_table(self, table, rows, path, columns=None, inject=True, extra_cols=None):
        if not rows:
            return
        column_names = list(columns or self.schema[table].colnames)
        if extra_cols:
            column_names += list(extra_cols)
        rows, anomaly_records = self.injector.inject(table, rows) if inject else (rows, [])
        file_anomaly = self.planned_file_errors.pop((table, os.path.basename(path)), None)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        encoding, delimiter, header = "utf-8", ";", True
        if file_anomaly == "WRONG_ENCODING":
            encoding = "cp1252"
        elif file_anomaly == "WRONG_DELIMITER":
            delimiter = ","
        elif file_anomaly == "NO_HEADER":
            header = False
        elif file_anomaly == "EXTRA_COLUMN":
            column_names = column_names + ["COL_INCONNUE"]
        elif file_anomaly == "MISSING_COLUMN":
            dropped_column = self.random_generator.choice([column_name for column_name in column_names if column_name not in self.schema[table].pk])
            column_names = [column_name for column_name in column_names if column_name != dropped_column]
            file_anomaly_detail = f"colonne {dropped_column} absente"
        line_number_by_row_id = {}
        with open(path, "w", newline="", encoding=encoding, errors="replace") as output_file:
            if file_anomaly == "EMPTY_FILE":
                pass
            else:
                csv_writer = csv.writer(output_file, delimiter=delimiter, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
                if header:
                    csv_writer.writerow(column_names)
                for line_number, row in enumerate(rows, 1):
                    line_number_by_row_id[id(row)] = line_number
                    csv_writer.writerow([("X" if column_name == "COL_INCONNUE" else format_value(row.get(column_name))) for column_name in column_names])
        if file_anomaly == "TRUNCATED_LAST_LINE":
            with open(path, "rb+") as output_file:
                output_file.seek(0, 2)
                file_size = output_file.tell()
                output_file.truncate(max(0, file_size - 37))
        if file_anomaly:
            anomaly_detail = {"EXTRA_COLUMN": "colonne COL_INCONNUE en trop", "WRONG_ENCODING": "fichier encodé en Windows-1252 au lieu d'UTF-8",
                              "WRONG_DELIMITER": "séparateur ',' au lieu de ';'", "NO_HEADER": "ligne d'en-tête absente",
                              "EMPTY_FILE": f"fichier vide (0 octet) au lieu de {len(rows)} lignes",
                              "TRUNCATED_LAST_LINE": "dernière ligne tronquée (transfert interrompu)"}.get(file_anomaly) or file_anomaly_detail
            self.file_anomalies.append((self.relative_path(path), file_anomaly, anomaly_detail))
        if file_anomaly != "EMPTY_FILE":
            relative_file_path = self.relative_path(path)
            for row, anomaly_record in anomaly_records:
                self.ground_truth_writer.writerow([relative_file_path, line_number_by_row_id.get(id(row), ""), anomaly_record["table"], anomaly_record["pk"], anomaly_record["column"], anomaly_record["anomaly_type"],
                                                   anomaly_record["original_value"], anomaly_record["injected_value"]])
        self.volumes[table] = self.volumes.get(table, 0) + len(rows)

    def write_api(self, table, rows, folder, page_size=200):
        if not rows:
            return
        rows, anomaly_records = self.injector.inject(table, rows)
        os.makedirs(folder, exist_ok=True)
        pages = [rows[start_index:start_index + page_size] for start_index in range(0, len(rows), page_size)]
        position_by_row_id, files = {}, {}
        for page_number, chunk in enumerate(pages, 1):
            page_file_name = f"page_{page_number:03d}.json"
            items = []
            for item_number, row in enumerate(chunk, 1):
                item = {}
                for column_name in self.schema[table].colnames:
                    value = row.get(column_name)
                    if isinstance(value, date):
                        value = datetime(value.year, value.month, value.day).isoformat()
                    item[column_name.lower()] = value
                items.append(item)
                position_by_row_id[id(row)] = (page_file_name, item_number)
            body = {"page": page_number, "page_size": page_size, "total_items": len(rows), "total_pages": len(pages),
                    "next": f"page_{page_number + 1:03d}.json" if page_number < len(pages) else None, "items": items}
            with open(os.path.join(folder, page_file_name), "w", encoding="utf-8") as json_file:
                json.dump(body, json_file, ensure_ascii=False, indent=1)
        for row, anomaly_record in anomaly_records:
            page_file_name, item_number = position_by_row_id.get(id(row), ("", ""))
            self.ground_truth_writer.writerow([self.relative_path(os.path.join(folder, page_file_name)), f"item {item_number}", anomaly_record["table"], anomaly_record["pk"], anomaly_record["column"],
                                               anomaly_record["anomaly_type"], anomaly_record["original_value"], anomaly_record["injected_value"]])
        self.volumes[table] = self.volumes.get(table, 0) + len(rows)

    def close(self):
        self.ground_truth_file.close()
        with open(os.path.join(self.ground_truth_dir, "anomalies_fichiers.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["fichier", "type_anomalie", "detail"])
            csv_writer.writerows(self.file_anomalies)
        with open(os.path.join(self.ground_truth_dir, "evolutions_schema.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["date_effet", "table", "type", "detail"])
            csv_writer.writerows(self.schema_changes)
        with open(os.path.join(self.ground_truth_dir, "volumes.csv"), "w", newline="", encoding="utf-8") as output_file:
            csv_writer = csv.writer(output_file, delimiter=";")
            csv_writer.writerow(["table", "lignes"])
            csv_writer.writerows(sorted(self.volumes.items()))
