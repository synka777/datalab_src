
"""Lecture des métadonnées Oracle exportées (ALL_TAB_COLUMNS / ALL_CONSTRAINTS)."""
import csv
import os
from collections import defaultdict
from dataclasses import dataclass, field


@dataclass
class Column:
    name: str
    dtype: str              # VARCHAR2 / NUMBER / DATE / CLOB / BLOB
    length: int
    precision: int | None
    scale: int | None
    nullable: bool
    comment: str = ""


@dataclass
class Table:
    name: str
    columns: list = field(default_factory=list)
    pk: list = field(default_factory=list)
    fks: dict = field(default_factory=dict)      # colonne -> table référencée

    @property
    def colnames(self):
        return [column.name for column in self.columns]

    def col(self, name):
        return self._idx[name]

    def finalize(self):
        self._idx = {column.name: column for column in self.columns}


def _int(value):
    return int(value) if value not in ("", None) else None


def load_schema(meta_dir: str) -> dict:
    tables = {}
    with open(os.path.join(meta_dir, "OMP_columns.csv"), encoding="utf-8") as csv_file:
        rows = sorted(csv.DictReader(csv_file), key=lambda csv_row: (csv_row["TABLE_NAME"], int(csv_row["COLUMN_ID"])))
    for csv_row in rows:
        table = tables.setdefault(csv_row["TABLE_NAME"], Table(csv_row["TABLE_NAME"]))
        table.columns.append(Column(csv_row["COLUMN_NAME"], csv_row["DATA_TYPE"], _int(csv_row["DATA_LENGTH"]) or 0,
                                    _int(csv_row["DATA_PRECISION"]), _int(csv_row["DATA_SCALE"]),
                                    csv_row["NULLABLE"] == "Y", csv_row.get("COMMENTS") or ""))
    primary_keys = defaultdict(list)
    with open(os.path.join(meta_dir, "OMP_keys.csv"), encoding="utf-8") as csv_file:
        for csv_row in csv.DictReader(csv_file):
            table = tables.get(csv_row["TABLE_NAME"])
            if not table:
                continue
            if csv_row["CONSTRAINT_TYPE"] == "P":
                primary_keys[table.name].append((int(csv_row["POSITION"]), csv_row["COLUMN_NAME"]))
            elif csv_row["CONSTRAINT_TYPE"] == "R":
                table.fks[csv_row["COLUMN_NAME"]] = csv_row["REF_TABLE"]
    for table_name, table in tables.items():
        table.pk = [column_name for _, column_name in sorted(primary_keys[table_name])]
        table.finalize()
    return tables
