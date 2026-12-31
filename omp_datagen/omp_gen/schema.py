# ============================================================================
# FICHIER : schema.py  -  LE LECTEUR DU PLAN DES TABLES
# ----------------------------------------------------------------------------
# Rôle dans le projet : lire les deux fichiers metadata/OMP_columns.csv et OMP_keys.csv
# (exportés de la vraie base Oracle) et les ranger en mémoire dans des objets simples :
#   - Column : une colonne (nom, type, longueur, obligatoire ou non)
#   - Table  : une table (ses colonnes, sa clé primaire, ses clés étrangères)
# Tous les autres fichiers demandent ensuite à ce plan : "quelles colonnes a la table ORTR ?"
# C'est la SEULE partie réelle du projet : la structure. Le contenu, lui, est inventé.
# ============================================================================

"""Lecture des métadonnées Oracle exportées (ALL_TAB_COLUMNS / ALL_CONSTRAINTS)."""
import csv
import os
# dict qui crée automatiquement une liste vide quand on utilise une clé pour la première fois.
from collections import defaultdict
# Outils pour fabriquer des classes "boîtes de données" (comme dans config.py).
from dataclasses import dataclass, field


@dataclass
# Une colonne d'une table Oracle.
class Column:
    name: str
    dtype: str              # VARCHAR2 / NUMBER / DATE / CLOB / BLOB
    # Longueur maximale (pour un texte). Sert à générer des valeurs qui "rentrent" et aussi des valeurs trop longues volontaires.
    length: int
    precision: int | None
    scale: int | None
    # True si la colonne peut être vide. False = obligatoire (NOT NULL).
    nullable: bool
    # Commentaire métier de la colonne, tiré de la base Oracle (ex. "code activité").
    comment: str = ""


@dataclass
# Une table Oracle et tout ce qu'on sait d'elle.
class Table:
    name: str
    # Liste des colonnes, dans l'ordre de la base. field(default_factory=list) = liste vide propre à chaque table.
    columns: list = field(default_factory=list)
    # Noms des colonnes qui forment la clé primaire (l'identifiant unique d'une ligne).
    pk: list = field(default_factory=list)
    fks: dict = field(default_factory=dict)      # colonne -> table référencée

    @property
    # Liste des noms de colonnes uniquement.
    def colnames(self):
        return [column.name for column in self.columns]

    # Retrouve une colonne à partir de son nom.
    def col(self, name):
        return self._idx[name]

    # À appeler une fois la table remplie : prépare l'index nom -> colonne.
    def finalize(self):
        self._idx = {column.name: column for column in self.columns}


# Petite aide : convertit un texte en entier, ou renvoie None si la case est vide dans le CSV.
def _int(value):
    return int(value) if value not in ("", None) else None


# FONCTION PRINCIPALE du fichier : lit le dossier metadata/ et renvoie { "ORTR": Table, "VOYA": Table, ... }.
def load_schema(meta_dir: str) -> dict:
    tables = {}
    # Étape 1 : on ouvre le CSV qui décrit toutes les colonnes de toutes les tables.
    with open(os.path.join(meta_dir, "OMP_columns.csv"), encoding="utf-8") as csv_file:
        # On lit toutes les lignes, triées par table puis par numéro de colonne, pour garder l'ordre réel de la base.
        rows = sorted(csv.DictReader(csv_file), key=lambda csv_row: (csv_row["TABLE_NAME"], int(csv_row["COLUMN_ID"])))
    for csv_row in rows:
        # On retrouve la table correspondante, ou on la crée si c'est la première colonne vue de cette table.
        table = tables.setdefault(csv_row["TABLE_NAME"], Table(csv_row["TABLE_NAME"]))
        # On ajoute la colonne à la table, avec son nom, son type, sa longueur, sa précision
        table.columns.append(Column(csv_row["COLUMN_NAME"], csv_row["DATA_TYPE"], _int(csv_row["DATA_LENGTH"]) or 0,
                                    _int(csv_row["DATA_PRECISION"]), _int(csv_row["DATA_SCALE"]),
                                    # "Y" dans le CSV = la colonne peut être vide. Le comment est repris tel quel de la base.
                                    csv_row["NULLABLE"] == "Y", csv_row.get("COMMENTS") or ""))
    # Dictionnaire temporaire : pour chaque table, la liste des (position, colonne) de sa clé primaire.
    primary_keys = defaultdict(list)
    with open(os.path.join(meta_dir, "OMP_keys.csv"), encoding="utf-8") as csv_file:
        for csv_row in csv.DictReader(csv_file):
            table = tables.get(csv_row["TABLE_NAME"])
            # Si la table n'est pas connue (colonne absente de l'autre CSV), on ignore la ligne.
            if not table:
                continue
            # "P" = Primary key (clé primaire) : on mémorise la colonne et sa position (une clé peut avoir plusieurs colonnes).
            if csv_row["CONSTRAINT_TYPE"] == "P":
                primary_keys[table.name].append((int(csv_row["POSITION"]), csv_row["COLUMN_NAME"]))
            # "R" = Reference (clé étrangère) : cette colonne pointe vers une autre table.
            elif csv_row["CONSTRAINT_TYPE"] == "R":
                # On note "colonne -> table référencée". anomalies.py s'en sert pour fabriquer des clés orphelines.
                table.fks[csv_row["COLUMN_NAME"]] = csv_row["REF_TABLE"]
    for table_name, table in tables.items():
        table.pk = [column_name for _, column_name in sorted(primary_keys[table_name])]
        table.finalize()
    return tables
