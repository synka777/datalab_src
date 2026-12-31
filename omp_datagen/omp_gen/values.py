# ============================================================================
# FICHIER : values.py  -  LE REMPLISSEUR DE COLONNES
# ----------------------------------------------------------------------------
# Rôle dans le projet : une table OMP a souvent 50 à 100 colonnes, mais seules quelques-unes
# sont pilotées par les règles métier (facts.py et dims.py les renseignent à la main).
# Ce fichier remplit TOUTES LES AUTRES avec des valeurs plausibles, en devinant à partir de
# leur type Oracle, de leur longueur et de leur nom :
#   - une colonne "client" reçoit un vrai identifiant client existant ;
#   - une colonne texte courte reçoit un code, une colonne date reçoit une date proche, etc.
# Le résultat est le même à chaque exécution grâce à la seed (voir _h plus bas).
# Contient aussi format_value() : la façon dont une valeur Python est écrite dans un CSV.
# ============================================================================

"""Remplissage générique des colonnes "techniques" (non pilotées par les règles métier).

Chaque colonne reçoit un profil déterministe (taux de remplissage + générateur) calculé
à partir de son type Oracle, de sa longueur et de son nom. Les colonnes qui portent
une clé vers une autre table du périmètre piochent dans les clés existantes.
"""
# Pour calculer une empreinte (hash) : sert à dériver un nombre stable à partir d'un texte.
import hashlib
import random
from datetime import date, timedelta

# Colonne -> pool de clés valides (alimenté par dims.py)
# Dictionnaire "nom de colonne -> réservoir de clés valides". Si une colonne s'appelle CLT, on lui donne
# un code client qui existe vraiment (pioché dans le réservoir CLTS), pour éviter des liens cassés non voulus.
# Les réservoirs ("pools") sont remplis par dims.py (refresh_pools).
FK_POOLS = {
    # Toutes les colonnes qui désignent un client (client, client facturé, client payeur, siège...) -> réservoir des clients.
    "CLT": "CLTS", "FAC_CLT": "CLTS", "RGT_CLT": "CLTS", "CLTF": "CLTS", "SIEGE_CLT": "CLTS",
    "EMETFAC": "CLTS", "CLTS_ATL": "CLTS", "CLTPT": "CLTS",
    # Colonnes qui désignent un agent (AGEN) ou un conducteur (COND, COND1, COND2) -> réservoirs d'agents / de conducteurs.
    "AGEN": "AGEN", "COND": "COND", "COND1": "COND", "COND2": "COND", "AGENU": "SEDENT",
    # PORD, AGENU, ... = personnes de l'exploitation (sédentaires) qui saisissent ou suivent les commandes.
    "PORD": "SEDENT", "ACOM": "COMM", "APAF": "COMM", "AGENSUP": "SEDENT", "CODE_AGEN": "SEDENT",
    # Interlocuteur interne d'un litige : lui aussi un sédentaire.
    "INTERLOCUTEUR_INTERNE": "SEDENT",
    "TRAC": "TRAC", "REMQ": "REMQ", "REMQ1": "REMQ", "REMQ2": "REMQ",
    "AFFRETE": "AFFRETE", "RGT_AFRT": "AFFRETE", "SOCF": "SOC_INT", "SOCPRO": "SOC_INT",
    # Colonnes "société" : on n'a qu'une seule société interne, le code "61".
    "SOCUTI": "SOC_INT", "SOCEMP": "SOC_INT", "SOCREC": "SOC_INT", "SOC_HORSPARC": "AFFRETE",
    # EAN = code produit ; ACTI = activité ; PRST = prestation ; TITR = titre de facture.
    "EAN": "PROD", "ACTI": "ACTI", "PRST": "PRST", "TITR": "TITR", "TITREPF": "TITR",
    "AGCE": "AGCE", "AGCE_DEF": "AGCE", "AGCE_UTILISATRICE": "AGCE", "AGCE_PROPRIETAIRE": "AGCE",
    "CLECOM": "COM", "CLECOM1": "COM", "CLECOM2": "COM", "CLECOME": "COM", "CLECOMD": "COM", "CLECOMF": "COM",
    # CDTVA / TXCD = codes de TVA ; ID_MTFA = motif d'annulation ; LITG / NATURE = types de litiges.
    "CDTVA": "R119", "TXCD": "R119", "TXCD2": "R119", "ID_MTFA": "MTFA", "LITG": "LITG", "NATURE": "LITG_NAT",
}
# Codes fictifs pour les tables référencées HORS périmètre (MMEX, CONTRAT, PTLG, ...)
# Codes fictifs pour les colonnes qui pointent vers des tables ABSENTES de notre périmètre
# (la vraie base a des tables que nous ne reproduisons pas). On pioche dans une petite liste de valeurs inventées.
EXT_CODES = {
    "MMEX": ["CIT30", "BEN25", "PLA13", "FMA90", "TAUTO"], "MMEXN": ["CIT30", "BEN25", "PLA13"],
    # Codes de contrats fictifs (CT0001...), de sous-contrats (S1...), de langues (FR, EN, IT, DE).
    "MMEXR": ["CIT30", "BEN25"], "CONTRAT": ["CT0001", "CT0002", "CT0003", "CT0010", "CT0042"],
    "CONTRAT2": ["CT0001", "CT0010"], "SCONTRAT": ["S1", "S2", "S3"], "SCONTRAT2": ["S1", "S2"],
    # None = pas de liste de valeurs : la colonne PTLG sera remplie autrement (par facts.py).
    "PTLG": None, "LANGUE": ["FR", "EN", "IT", "DE"], "DCPG1": ["D01", "D02"], "DCPG2": ["D01", "D03"],
    # Valeurs "facture électronique" : types d'adresse, types de facture (380 = facture, 381 = avoir).
    "FE_TYPE_ADRESSE": ["0225", "0009"], "FE_TYPE_ADRESSE_ACHAT": ["0225"],
    "FE_TYPE_ADRESSE_VENDEUR": ["0225"], "FE_TYPE_ADRESSE_ACHETEUR": ["0225", "0009"],
    "FE_TYPE_ADRESSE_PAYEUR": ["0225"], "FE_TYPE_ADRESSE_FACTURE": ["0225"],
    "FE_TYPE_ADRESSE_REGLE_A": ["0225"], "FE_TYPE_FACTURE": ["380", "381"],
    "FE_CADRE_FACTURATION": ["S1", "B1"], "FE_CATEGORIE_TVA": ["S", "E", "AE"],
    "ZGEO": ["ZRA", "ZSE", "ZIF", "ZNE"], "REGION": ["ARA", "PAC", "IDF", "BFC", "GES"],
    "LCPF": ["LC1", "LC2"], "VTET": [1, 2, 3], "AFFAIRE_ID": [101, 102, 103, 104],
    "ID_CONTRAT_LIGNE": [5001, 5002, 5003], "FM0_BEN": ["BEN01", "BEN02"], "FM0_BEN2": ["BEN01"],
    # Identifiants de zones, de préfixes, de normes de lavage : de petites listes d'entiers.
    "ZONE_ID": [11, 12, 13], "ID_PREFIXE1": [1, 2], "ID_PREFIXE2": [1], "ID_NORME_LAVAGE": [1, 2, 3],
    "DEVISE": ["EUR"], "DVFCT": ["EUR"], "DVSCT": ["EUR"], "DVFAC": ["EUR"],
}

# Petit vocabulaire du métier (transport, béton, chantier...). Sert à fabriquer des textes libres crédibles.
WORDS = ("TRANSPORT VRAC LIVRAISON CHANTIER CIMENT BETON GRANULATS CITERNE BENNE PLATEAU DEPOT "
         "CENTRALE CARRIERE SITE ZONE INDUSTRIELLE ACCES QUAI ATTENTE CONTROLE CLIENT NOTE "
         "SECURITE HORAIRE MATIN APRES-MIDI APPELER AVANT ARRIVEE BADGE OBLIGATOIRE "
         "DÉPÔT ACCÈS SÉCURITÉ ARRIVÉE PRÉVENIR RÉCEPTION ÉQUIPEMENT").split()


# Transforme un ensemble de valeurs (ex. seed + table + colonne) en un grand nombre toujours identique pour les mêmes entrées.
def _stable_hash(*parts) -> int:
    # MD5 donne une empreinte stable ; on garde 12 caractères hexadécimaux convertis en nombre.
    # Pourquoi pas le hasard direct ? Pour qu'une colonne ait toujours le même "profil" à chaque exécution.
    return int(hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()[:12], 16)


# Le "remplisseur" : un seul objet, créé par generate.py, utilisé par dims.py et facts.py.
class Filler:
    # Constructeur : on lui donne le plan des tables, les réservoirs de clés valides et la seed.
    def __init__(self, schema, pools, seed):
        self.schema, self.pools, self.seed = schema, pools, seed
        # Cache : le profil de chaque colonne n'est calculé qu'une fois, puis réutilisé.
        self._profiles = {}

    # ------------------------------------------------------------------ profils
    # Calcule le "profil" d'une colonne = (probabilité qu'elle soit remplie, fonction qui fabrique sa valeur).
    def _profile(self, table, column):
        key = (table, column.name)
        if key in self._profiles:
            return self._profiles[key]
        # Générateur de hasard PROPRE à cette colonne, initialisé avec la seed + la table + la colonne. Résultat : stable d'une exécution à l'autre.
        profile_rng = random.Random(_stable_hash(self.seed, table, column.name))
        column_name = column.name
        # Les BLOB (fichiers binaires) ne sont jamais remplis.
        if column.dtype == "BLOB":
            profile = (0.0, None)
        else:
            # Colonne obligatoire -> toujours remplie (1.0). Colonne facultative -> 0 % (35 chances sur 100), 12 % (25/100) ou 85 % (40/100) des lignes.
            fill_rate = 1.0 if not column.nullable else profile_rng.choices([0.0, 0.12, 0.85], [35, 25, 40])[0]
            # Les gros textes (CLOB) sont remplis au maximum 10 % du temps, pour ne pas alourdir les fichiers.
            if column.dtype == "CLOB":
                fill_rate = min(fill_rate, 0.1)
            # Colonnes de montants (MT...), prix (PX...), valeurs (VAL...) facultatives : presque toujours vides (5 % max), car les vrais montants sont posés par facts.py.
            if column_name.startswith(("MT", "PX", "VAL")) and column.nullable:   # montants non pilotés -> rares
                # Plafond à 5 %.
                fill_rate = min(fill_rate, 0.05)
            # On associe le taux de remplissage à une fonction génératrice choisie selon la colonne.
            profile = (fill_rate, self._make_gen(table, column, profile_rng))
        self._profiles[key] = profile
        return profile

    # Fabrique la fonction qui génère les valeurs d'une colonne. C'est une grande série de "si la colonne ressemble à ça, alors génère ça".
    def _make_gen(self, table, column, profile_rng):
        column_name, max_length = column.name, column.length
        # Cas 1 : la colonne est une clé qui pointe vers une autre table du périmètre.
        if column_name in FK_POOLS:
            pool_name = FK_POOLS[column_name]
            # On renvoie une mini-fonction : "pioche une clé au hasard dans le réservoir" (ou None si le réservoir est encore vide).
            return lambda random_generator, base_date: random_generator.choice(self.pools[pool_name]) if self.pools.get(pool_name) else None
        # Cas 2 : la colonne pointe vers une table hors périmètre -> on utilise la liste de codes fictifs.
        if column_name in EXT_CODES and EXT_CODES[column_name]:
            allowed_values = EXT_CODES[column_name]
            return lambda random_generator, base_date: random_generator.choice(allowed_values)
        # Cas 3 : colonnes commençant par LSTV_ = valeurs issues de la table de listes de valeurs (statuts, motifs...).
        if column_name.startswith("LSTV_"):
            return lambda random_generator, base_date: random_generator.choice(self.pools["LSTV_ANY"])
        # Cas 4 : colonne pays -> 92 % France (250), puis Suisse (756), Italie (380), Allemagne (276).
        if column_name == "PAYS" and column.dtype == "NUMBER":
            return lambda random_generator, base_date: random_generator.choices([250, 756, 380, 276], [92, 4, 3, 1])[0]
        # Cas 5 : colonne date -> une date proche de la date de référence de la ligne.
        if column.dtype == "DATE":
            # Pour cette colonne, on choisit une fois pour toutes une fenêtre (par ex. de -30 à 0 jours, ou +30 à +400 jours).
            lower_bound, upper_bound = profile_rng.choice([(-30, 0), (0, 30), (-400, -30), (30, 400), (-3, 3)])
            # Mini-fonction : date de référence + un nombre de jours aléatoire dans la fenêtre (ou None si pas de date de référence).
            return lambda random_generator, base_date: base_date + timedelta(days=random_generator.randint(lower_bound, upper_bound)) if base_date else None
        # Cas 6 : gros texte -> une phrase de 3 à 9 mots du vocabulaire WORDS.
        if column.dtype in ("CLOB",):
            # Assemble des mots au hasard avec des espaces, et met une majuscule au début.
            return lambda random_generator, base_date: " ".join(random_generator.choice(WORDS) for _ in range(random_generator.randint(3, 9))).capitalize()
        # Cas 7 : colonnes dont le nom commence par H (heures) et qui ont des décimales -> heure décimale entre 5 et 19 (arrondie au quart d'heure).
        if column.dtype == "NUMBER" and (column_name[:1] == "H" and column_name[1:2] in ("", "C", "R", "P", "D", "1", "2", "S", "O")) and (column.scale or 0) > 0:
            return lambda random_generator, base_date: round(random_generator.randint(5, 19) + random_generator.choice([0, .25, .5, .75]), 2)   # heures décimales
        if column.dtype == "NUMBER":
            precision, scale = column.precision or 9, column.scale or 0
            if scale == 0:
                if precision == 1:
                    weights = profile_rng.choice([(90, 10), (70, 30), (50, 50)])
                    return lambda random_generator, base_date: random_generator.choices([0, 1], weights)[0]
                # Valeur maximale : entre 9 et 99 999, sans dépasser ce que la colonne Oracle accepte.
                upper_bound = min(10 ** precision - 1, profile_rng.choice([9, 99, 999, 9999, 99999]))
                # Colonne à petit nombre de chiffres -> on prépare une petite liste de valeurs possibles
                if precision <= 3:
                    domain = sorted(profile_rng.sample(range(0, upper_bound + 1), min(6, upper_bound + 1)))
                    return lambda random_generator, base_date: random_generator.choice(domain)
                return lambda random_generator, base_date: random_generator.randint(0, upper_bound)
            # Nombre à virgule : on calcule la valeur maximale possible selon la précision Oracle.
            upper_bound = min(10 ** (precision - scale) - 1, profile_rng.choice([1, 10, 100, 1000, 10000]))
            # Nombre de décimales conservées (2 en général, 4 pour les petits taux).
            decimals = min(scale, 2 if upper_bound > 1 else 4)
            return lambda random_generator, base_date: round(random_generator.uniform(0, upper_bound), decimals)
        # VARCHAR2
        # Cas 9 : texte d'1 caractère -> un drapeau du type O/N, A/B/C ou V/F.
        if max_length <= 1:
            domain = profile_rng.choice([["O", "N"], ["O", "N"], ["N", "O", " "], ["A", "B", "C"], ["V", "F"]])
            # Poids aléatoire pour chaque lettre (certaines seront plus fréquentes).
            weights = [profile_rng.randint(1, 9) for _ in domain]
            return lambda random_generator, base_date: random_generator.choices(domain, weights)[0]
        # Cas 10 : texte court (2 à 5 caractères) -> une petite liste de codes inventés.
        if max_length <= 5:
            # Alphabet utilisé (lettres sans I/O pour éviter la confusion avec 1/0, + chiffres).
            alphabet = "ABCDEFGHJKLMNPRSTUVZ0123456789"
            # De 2 à 7 codes fabriqués au hasard, une fois pour toute la colonne.
            domain = ["".join(profile_rng.choice(alphabet) for _ in range(profile_rng.randint(1, max_length))) for _ in range(profile_rng.randint(2, 7))]
            return lambda random_generator, base_date: random_generator.choice(domain)
        # Cas 11 : texte moyen, ou colonne dont le nom évoque une référence (REF, NUM, CODE, ID, CMR, BON, TEL).
        if max_length <= 20 or column_name.startswith(("REF", "NUM", "CODE", "ID", "CMR", "BON", "TEL")):
            prefix = column_name[:3]
            width = max(1, min(max_length - len(prefix), 8))
            # Fabrique une référence du type REF0048213 et la coupe à la longueur autorisée.
            return lambda random_generator, base_date: f"{prefix}{random_generator.randint(0, 10 ** width - 1):0{width}d}"[:max_length]
        # Cas par défaut : longs textes -> 2 à 6 mots du vocabulaire, coupés à la longueur de la colonne.
        return lambda random_generator, base_date: " ".join(random_generator.choice(WORDS) for _ in range(random_generator.randint(2, 6)))[:max_length]

    # ------------------------------------------------------------------ API
    # FONCTION PRINCIPALE du remplisseur : complète une ligne (dictionnaire) avec toutes les colonnes qui n'y figurent pas encore.
    def fill(self, table, row, random_generator, base_date):
        """Complète les colonnes absentes de `row` (dict) selon leur profil."""
        for column in self.schema[table].columns:
            # Si la colonne a déjà une valeur (posée par facts.py ou dims.py, donc pilotée par le métier)
            if column.name in row:
                continue
            # Sinon on récupère son profil : (taux de remplissage, fonction génératrice).
            fill_rate, generator = self._profile(table, column)
            # La colonne est remplie si elle est obligatoire (taux 1.0) ou si un tirage tombe sous son taux de remplissage.
            if fill_rate and generator and (fill_rate >= 1.0 or random_generator.random() < fill_rate):
                row[column.name] = generator(random_generator, base_date)
            else:
                row[column.name] = None
        return row


# ---------------------------------------------------------------------- formatage CSV
# Convertit une valeur Python en texte pour le CSV. Utilisé par writers.py et anomalies.py.
def format_value(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, float):
        text = f"{value:.6f}".rstrip("0").rstrip(".")
        # Puis on enlève les zéros inutiles (12.500000 -> 12.5) ; "-0" devient "0".
        return text if text not in ("-0", "") else "0"
    if isinstance(value, date):
        return value.isoformat()
    return str(value)
