
"""Remplissage générique des colonnes "techniques" (non pilotées par les règles métier).

Chaque colonne reçoit un profil déterministe (taux de remplissage + générateur) calculé
à partir de son type Oracle, de sa longueur et de son nom. Les colonnes qui portent
une clé vers une autre table du périmètre piochent dans les clés existantes.
"""
import hashlib
import random
from datetime import date, timedelta

FK_POOLS = {
    "CLT": "CLTS", "FAC_CLT": "CLTS", "RGT_CLT": "CLTS", "CLTF": "CLTS", "SIEGE_CLT": "CLTS",
    "EMETFAC": "CLTS", "CLTS_ATL": "CLTS", "CLTPT": "CLTS",
    "AGEN": "AGEN", "COND": "COND", "COND1": "COND", "COND2": "COND", "AGENU": "SEDENT",
    "PORD": "SEDENT", "ACOM": "COMM", "APAF": "COMM", "AGENSUP": "SEDENT", "CODE_AGEN": "SEDENT",
    "INTERLOCUTEUR_INTERNE": "SEDENT",
    "TRAC": "TRAC", "REMQ": "REMQ", "REMQ1": "REMQ", "REMQ2": "REMQ",
    "AFFRETE": "AFFRETE", "RGT_AFRT": "AFFRETE", "SOCF": "SOC_INT", "SOCPRO": "SOC_INT",
    "SOCUTI": "SOC_INT", "SOCEMP": "SOC_INT", "SOCREC": "SOC_INT", "SOC_HORSPARC": "AFFRETE",
    "EAN": "PROD", "ACTI": "ACTI", "PRST": "PRST", "TITR": "TITR", "TITREPF": "TITR",
    "AGCE": "AGCE", "AGCE_DEF": "AGCE", "AGCE_UTILISATRICE": "AGCE", "AGCE_PROPRIETAIRE": "AGCE",
    "CLECOM": "COM", "CLECOM1": "COM", "CLECOM2": "COM", "CLECOME": "COM", "CLECOMD": "COM", "CLECOMF": "COM",
    "CDTVA": "R119", "TXCD": "R119", "TXCD2": "R119", "ID_MTFA": "MTFA", "LITG": "LITG", "NATURE": "LITG_NAT",
}
EXT_CODES = {
    "MMEX": ["CIT30", "BEN25", "PLA13", "FMA90", "TAUTO"], "MMEXN": ["CIT30", "BEN25", "PLA13"],
    "MMEXR": ["CIT30", "BEN25"], "CONTRAT": ["CT0001", "CT0002", "CT0003", "CT0010", "CT0042"],
    "CONTRAT2": ["CT0001", "CT0010"], "SCONTRAT": ["S1", "S2", "S3"], "SCONTRAT2": ["S1", "S2"],
    "PTLG": None, "LANGUE": ["FR", "EN", "IT", "DE"], "DCPG1": ["D01", "D02"], "DCPG2": ["D01", "D03"],
    "FE_TYPE_ADRESSE": ["0225", "0009"], "FE_TYPE_ADRESSE_ACHAT": ["0225"],
    "FE_TYPE_ADRESSE_VENDEUR": ["0225"], "FE_TYPE_ADRESSE_ACHETEUR": ["0225", "0009"],
    "FE_TYPE_ADRESSE_PAYEUR": ["0225"], "FE_TYPE_ADRESSE_FACTURE": ["0225"],
    "FE_TYPE_ADRESSE_REGLE_A": ["0225"], "FE_TYPE_FACTURE": ["380", "381"],
    "FE_CADRE_FACTURATION": ["S1", "B1"], "FE_CATEGORIE_TVA": ["S", "E", "AE"],
    "ZGEO": ["ZRA", "ZSE", "ZIF", "ZNE"], "REGION": ["ARA", "PAC", "IDF", "BFC", "GES"],
    "LCPF": ["LC1", "LC2"], "VTET": [1, 2, 3], "AFFAIRE_ID": [101, 102, 103, 104],
    "ID_CONTRAT_LIGNE": [5001, 5002, 5003], "FM0_BEN": ["BEN01", "BEN02"], "FM0_BEN2": ["BEN01"],
    "ZONE_ID": [11, 12, 13], "ID_PREFIXE1": [1, 2], "ID_PREFIXE2": [1], "ID_NORME_LAVAGE": [1, 2, 3],
    "DEVISE": ["EUR"], "DVFCT": ["EUR"], "DVSCT": ["EUR"], "DVFAC": ["EUR"],
}

WORDS = ("TRANSPORT VRAC LIVRAISON CHANTIER CIMENT BETON GRANULATS CITERNE BENNE PLATEAU DEPOT "
         "CENTRALE CARRIERE SITE ZONE INDUSTRIELLE ACCES QUAI ATTENTE CONTROLE CLIENT NOTE "
         "SECURITE HORAIRE MATIN APRES-MIDI APPELER AVANT ARRIVEE BADGE OBLIGATOIRE "
         "DÉPÔT ACCÈS SÉCURITÉ ARRIVÉE PRÉVENIR RÉCEPTION ÉQUIPEMENT").split()


def _stable_hash(*parts) -> int:
    return int(hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()[:12], 16)


class Filler:
    def __init__(self, schema, pools, seed):
        self.schema, self.pools, self.seed = schema, pools, seed
        self._profiles = {}

    def _profile(self, table, column):
        key = (table, column.name)
        if key in self._profiles:
            return self._profiles[key]
        profile_rng = random.Random(_stable_hash(self.seed, table, column.name))
        column_name = column.name
        if column.dtype == "BLOB":
            profile = (0.0, None)
        else:
            fill_rate = 1.0 if not column.nullable else profile_rng.choices([0.0, 0.12, 0.85], [35, 25, 40])[0]
            if column.dtype == "CLOB":
                fill_rate = min(fill_rate, 0.1)
            if column_name.startswith(("MT", "PX", "VAL")) and column.nullable:   # montants non pilotés -> rares
                fill_rate = min(fill_rate, 0.05)
            profile = (fill_rate, self._make_gen(table, column, profile_rng))
        self._profiles[key] = profile
        return profile

    def _make_gen(self, table, column, profile_rng):
        column_name, max_length = column.name, column.length
        if column_name in FK_POOLS:
            pool_name = FK_POOLS[column_name]
            return lambda random_generator, base_date: random_generator.choice(self.pools[pool_name]) if self.pools.get(pool_name) else None
        if column_name in EXT_CODES and EXT_CODES[column_name]:
            allowed_values = EXT_CODES[column_name]
            return lambda random_generator, base_date: random_generator.choice(allowed_values)
        if column_name.startswith("LSTV_"):
            return lambda random_generator, base_date: random_generator.choice(self.pools["LSTV_ANY"])
        if column_name == "PAYS" and column.dtype == "NUMBER":
            return lambda random_generator, base_date: random_generator.choices([250, 756, 380, 276], [92, 4, 3, 1])[0]
        if column.dtype == "DATE":
            lower_bound, upper_bound = profile_rng.choice([(-30, 0), (0, 30), (-400, -30), (30, 400), (-3, 3)])
            return lambda random_generator, base_date: base_date + timedelta(days=random_generator.randint(lower_bound, upper_bound)) if base_date else None
        if column.dtype in ("CLOB",):
            return lambda random_generator, base_date: " ".join(random_generator.choice(WORDS) for _ in range(random_generator.randint(3, 9))).capitalize()
        if column.dtype == "NUMBER" and (column_name[:1] == "H" and column_name[1:2] in ("", "C", "R", "P", "D", "1", "2", "S", "O")) and (column.scale or 0) > 0:
            return lambda random_generator, base_date: round(random_generator.randint(5, 19) + random_generator.choice([0, .25, .5, .75]), 2)   # heures décimales
        if column.dtype == "NUMBER":
            precision, scale = column.precision or 9, column.scale or 0
            if scale == 0:
                if precision == 1:
                    weights = profile_rng.choice([(90, 10), (70, 30), (50, 50)])
                    return lambda random_generator, base_date: random_generator.choices([0, 1], weights)[0]
                upper_bound = min(10 ** precision - 1, profile_rng.choice([9, 99, 999, 9999, 99999]))
                if precision <= 3:
                    domain = sorted(profile_rng.sample(range(0, upper_bound + 1), min(6, upper_bound + 1)))
                    return lambda random_generator, base_date: random_generator.choice(domain)
                return lambda random_generator, base_date: random_generator.randint(0, upper_bound)
            upper_bound = min(10 ** (precision - scale) - 1, profile_rng.choice([1, 10, 100, 1000, 10000]))
            decimals = min(scale, 2 if upper_bound > 1 else 4)
            return lambda random_generator, base_date: round(random_generator.uniform(0, upper_bound), decimals)
        if max_length <= 1:
            domain = profile_rng.choice([["O", "N"], ["O", "N"], ["N", "O", " "], ["A", "B", "C"], ["V", "F"]])
            weights = [profile_rng.randint(1, 9) for _ in domain]
            return lambda random_generator, base_date: random_generator.choices(domain, weights)[0]
        if max_length <= 5:
            alphabet = "ABCDEFGHJKLMNPRSTUVZ0123456789"
            domain = ["".join(profile_rng.choice(alphabet) for _ in range(profile_rng.randint(1, max_length))) for _ in range(profile_rng.randint(2, 7))]
            return lambda random_generator, base_date: random_generator.choice(domain)
        if max_length <= 20 or column_name.startswith(("REF", "NUM", "CODE", "ID", "CMR", "BON", "TEL")):
            prefix = column_name[:3]
            width = max(1, min(max_length - len(prefix), 8))
            return lambda random_generator, base_date: f"{prefix}{random_generator.randint(0, 10 ** width - 1):0{width}d}"[:max_length]
        return lambda random_generator, base_date: " ".join(random_generator.choice(WORDS) for _ in range(random_generator.randint(2, 6)))[:max_length]

    def fill(self, table, row, random_generator, base_date):
        """Complète les colonnes absentes de `row` (dict) selon leur profil."""
        for column in self.schema[table].columns:
            if column.name in row:
                continue
            fill_rate, generator = self._profile(table, column)
            if fill_rate and generator and (fill_rate >= 1.0 or random_generator.random() < fill_rate):
                row[column.name] = generator(random_generator, base_date)
            else:
                row[column.name] = None
        return row


def format_value(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, float):
        text = f"{value:.6f}".rstrip("0").rstrip(".")
        return text if text not in ("-0", "") else "0"
    if isinstance(value, date):
        return value.isoformat()
    return str(value)
