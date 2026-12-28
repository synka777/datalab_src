
"""Dimensions (référentiels OMP) : génération initiale + évolutions mensuelles (SCD).

Toutes les valeurs sont fictives. Les villes / codes postaux sont réels (donnée publique).
"""
import random
import string
from datetime import date, timedelta

CITIES = [
    ("73000", "CHAMBERY", "73"), ("73200", "ALBERTVILLE", "73"), ("73100", "AIX-LES-BAINS", "73"),
    ("73300", "SAINT-JEAN-DE-MAURIENNE", "73"), ("73400", "UGINE", "73"), ("73600", "MOUTIERS", "73"),
    ("74000", "ANNECY", "74"), ("74100", "ANNEMASSE", "74"), ("74200", "THONON-LES-BAINS", "74"),
    ("74300", "CLUSES", "74"), ("74150", "RUMILLY", "74"), ("74800", "LA ROCHE-SUR-FORON", "74"),
    ("38000", "GRENOBLE", "38"), ("38300", "BOURGOIN-JALLIEU", "38"), ("38200", "VIENNE", "38"),
    ("38500", "VOIRON", "38"), ("38400", "SAINT-MARTIN-D'HERES", "38"), ("38090", "VILLEFONTAINE", "38"),
    ("38080", "L'ISLE-D'ABEAU", "38"), ("38160", "SAINT-MARCELLIN", "38"),
    ("69007", "LYON", "69"), ("69100", "VILLEURBANNE", "69"), ("69400", "VILLEFRANCHE-SUR-SAONE", "69"),
    ("69800", "SAINT-PRIEST", "69"), ("69200", "VENISSIEUX", "69"), ("69330", "MEYZIEU", "69"),
    ("01000", "BOURG-EN-BRESSE", "01"), ("01100", "OYONNAX", "01"), ("01500", "AMBERIEU-EN-BUGEY", "01"),
    ("01300", "BELLEY", "01"), ("42000", "SAINT-ETIENNE", "42"), ("42300", "ROANNE", "42"),
    ("42400", "SAINT-CHAMOND", "42"), ("26000", "VALENCE", "26"), ("26200", "MONTELIMAR", "26"),
    ("26100", "ROMANS-SUR-ISERE", "26"), ("07000", "PRIVAS", "07"), ("07200", "AUBENAS", "07"),
    ("07100", "ANNONAY", "07"), ("05000", "GAP", "05"), ("05100", "BRIANCON", "05"),
    ("04000", "DIGNE-LES-BAINS", "04"), ("04100", "MANOSQUE", "04"), ("84000", "AVIGNON", "84"),
    ("84200", "CARPENTRAS", "84"), ("84100", "ORANGE", "84"), ("13015", "MARSEILLE", "13"),
    ("13100", "AIX-EN-PROVENCE", "13"), ("13500", "MARTIGUES", "13"), ("13300", "SALON-DE-PROVENCE", "13"),
    ("13200", "ARLES", "13"), ("83000", "TOULON", "83"), ("83300", "DRAGUIGNAN", "83"),
    ("06200", "NICE", "06"), ("06400", "CANNES", "06"), ("06600", "ANTIBES", "06"),
    ("30000", "NIMES", "30"), ("30100", "ALES", "30"), ("34000", "MONTPELLIER", "34"),
    ("34500", "BEZIERS", "34"), ("11000", "CARCASSONNE", "11"), ("31000", "TOULOUSE", "31"),
    ("21000", "DIJON", "21"), ("21200", "BEAUNE", "21"), ("71100", "CHALON-SUR-SAONE", "71"),
    ("71000", "MACON", "71"), ("71200", "LE CREUSOT", "71"), ("39000", "LONS-LE-SAUNIER", "39"),
    ("39100", "DOLE", "39"), ("25000", "BESANCON", "25"), ("25200", "MONTBELIARD", "25"),
    ("90000", "BELFORT", "90"), ("70000", "VESOUL", "70"), ("63000", "CLERMONT-FERRAND", "63"),
    ("63100", "CLERMONT-FERRAND", "63"), ("63200", "RIOM", "63"), ("03100", "MONTLUCON", "03"),
    ("03200", "VICHY", "03"), ("43000", "LE PUY-EN-VELAY", "43"), ("15000", "AURILLAC", "15"),
    ("58000", "NEVERS", "58"), ("18000", "BOURGES", "18"), ("45000", "ORLEANS", "45"),
    ("75019", "PARIS", "75"), ("92000", "NANTERRE", "92"), ("93200", "SAINT-DENIS", "93"),
    ("94000", "CRETEIL", "94"), ("77000", "MELUN", "77"), ("91000", "EVRY-COURCOURONNES", "91"),
    ("67000", "STRASBOURG", "67"), ("68100", "MULHOUSE", "68"), ("57000", "METZ", "57"),
    ("54000", "NANCY", "54"), ("51100", "REIMS", "51"), ("10000", "TROYES", "10"),
]
FOREIGN = [("1201", "GENEVE", 756), ("1003", "LAUSANNE", 756), ("10121", "TORINO", 380),
           ("11100", "AOSTA", 380), ("20121", "MILANO", 380), ("79098", "FREIBURG", 276)]

AGENCES = [("01", "CHAMBERY", "73000"), ("02", "GRENOBLE", "38000"), ("03", "LYON", "69007"),
           ("04", "ANNECY", "74000"), ("05", "VALENCE", "26000"), ("06", "MARSEILLE", "13015"),
           ("08", "DIJON", "21000"), ("09", "CLERMONT-FERRAND", "63000"), ("10", "SAINT-ETIENNE", "42000"),
           ("07", "AGENCE TECHNIQUE", "73000")]     # 07 = agence technique exclue par les règles métier

PRENOMS = ("JEAN PIERRE LUC MARC PAUL ANNE JULIE THOMAS NICOLAS SOPHIE KARIM LEA HUGO ELODIE YANN "
           "MEHDI CLAIRE ANTOINE JULIEN SARAH KEVIN LAURA MATHIS INES DAVID SAMIR CAMILLE ROMAIN "
           "MANON FABIEN SYLVAIN AURELIE CEDRIC NADIA BRUNO VINCENT CHLOE OLIVIER EMMA ALEXIS").split()
NOMS = ("MORVELLAN CASTAGNET BRIZOLLE DUFAUX VERNOTTE PELLISSARD GALMICHE BOURDILLAT CHAPOTON "
        "FERRANDIN LACOSTERE MARGERAZ PONCELIN QUINTARD ROUVELLET SAVOYAZ TERRANDIN VAUCHERET "
        "ARMANDET BELLEVAUX COLLOMBIN DAVOINE ESPINASSE FOURNEYRON GUILLERMIN HUMBERTAZ JACQUEMOD "
        "LOMBARDET MOLLARDIN NOVARINA OLLIVIER PERRISSIN REYMONDAZ SIBUETTE TOURNIER-VAL VIBERTAZ "
        "ZANOLLI BERTHELAZ CHEVALLAY DEPOMMIER").split()
CLT_PREF = ["BETONS", "CARRIERES", "TRAVAUX PUBLICS", "MATERIAUX", "CONSTRUCTIONS", "PREFA",
            "NEGOCE", "TERRASSEMENTS", "BATIMENT", "CENTRALE BPE", "ENROBES", "MACONNERIE"]
CLT_SUFF = ["SAS", "SARL", "SA", "& FILS", "ET CIE", "GROUPE", ""]
STREETS = ["RUE DES ARTISANS", "AVENUE DE LA GARE", "ZA DES PRES", "ROUTE NATIONALE", "CHEMIN DU STADE",
           "ZI LES ILES", "RUE DU MOULIN", "ALLEE DES CEDRES", "PARC D'ACTIVITES DU LAC", "RUE DE L'INDUSTRIE"]

ACTIVITES = [("BPE", "TRANSPORT BETON PRET EMPLOI", "VR", "BE", "M3"), ("GRA", "TRANSPORT GRANULATS", "VR", "GR", "T"),
             ("CIM", "TRANSPORT CIMENT VRAC", "CI", "PU", "T"), ("CIS", "TRANSPORT CIMENT SAC", "PL", "PA", "PA"),
             ("PAL", "TRANSPORT PALETTES", "PL", "PA", "PA"), ("ENR", "TRANSPORT ENROBES", "VR", "EN", "T"),
             ("TER", "TRANSPORT DEBLAIS TERRES", "VR", "TE", "T"), ("CEN", "TRANSPORT CENDRES", "CI", "PU", "T"),
             ("CHX", "TRANSPORT CHAUX", "CI", "PU", "T"), ("BIG", "TRANSPORT BIG-BAGS", "PL", "PA", "PA"),
             ("LOC", "LOCATION AVEC CHAUFFEUR", "LC", "JR", "H"), ("NAV", "NAVETTE INTER-SITES", "VR", "GR", "T"),
             ("OLD", "ACTIVITE HISTORIQUE", "VR", "GR", "T")]
ACTI_WEIGHTS = {"BPE": 14, "GRA": 18, "CIM": 22, "CIS": 6, "PAL": 7, "ENR": 6, "TER": 8, "CEN": 3,
                "CHX": 3, "BIG": 3, "LOC": 4, "NAV": 6, "OLD": 0}
PRODUITS = {"BPE": ["BETON C20/25", "BETON C25/30", "BETON C30/37", "BETON FIBRE", "BETON AUTOPLACANT"],
            "GRA": ["SABLE 0/4", "GRAVIER 4/10", "GRAVIER 10/20", "TOUT-VENANT 0/31.5", "BALLAST 31.5/50"],
            "CIM": ["CIMENT CEM I 52.5", "CIMENT CEM II 42.5", "CIMENT CEM III", "CIMENT PROMPT"],
            "CIS": ["CIMENT CEM II SAC 35KG", "CIMENT BLANC SAC 25KG"], "PAL": ["PALETTE BLOCS", "PALETTE BORDURES", "PALETTE PAVES"],
            "ENR": ["ENROBE BBSG 0/10", "GRAVE BITUME"], "TER": ["TERRE VEGETALE", "DEBLAIS INERTES"],
            "CEN": ["CENDRES VOLANTES"], "CHX": ["CHAUX VIVE", "CHAUX HYDRAULIQUE"], "BIG": ["BIG-BAG MORTIER"],
            "LOC": ["PRESTATION HORAIRE"], "NAV": ["CLINKER", "CALCAIRE CONCASSE"], "OLD": ["PRODUIT ANCIEN"]}
PRESTATIONS = [("TL", "TRANSPORT COMPLET"), ("TP", "TRANSPORT PARTIEL"), ("NAV", "NAVETTE"),
               ("MAN", "MANUTENTION"), ("ATT", "ATTENTE FACTUREE"), ("POMP", "POMPAGE"), ("URG", "LIVRAISON URGENTE")]

LSTV = {  # PREF -> [(MOTCLE, LIB)]
    "DASH": [("CREE", "CREE"), ("PLANIF", "PLANIFIE"), ("ENCOURS", "EN COURS"), ("LIVRE", "LIVRE"),
             ("CLOT", "CLOTURE"), ("ANNUL", "ANNULE")],
    "VOYA_PB": [("RETARD", "RETARD CHAUFFEUR"), ("PANNE", "PANNE VEHICULE"), ("ACCES", "ACCES CHANTIER IMPOSSIBLE"),
                ("REFUS", "REFUS CLIENT"), ("DOC", "DOCUMENT MANQUANT"), ("QTE", "ECART DE QUANTITE")],
    "LITIGE_DECL": [("CLIENT", "DECLARE PAR CLIENT"), ("COND", "DECLARE PAR CONDUCTEUR"), ("EXPL", "DECLARE PAR EXPLOITATION")],
    "LITIGE_RESP": [("SATM", "RESPONSABILITE INTERNE"), ("AFF", "RESPONSABILITE AFFRETE"), ("CLI", "RESPONSABILITE CLIENT")],
    "STATUT_PERSO": [("OUVERT", "OUVERT"), ("ATTENTE", "EN ATTENTE"), ("CLOS", "CLOS")],
    "PARC_TYPEVEHL": [("TRACT", "TRACTEUR"), ("PORTEUR", "PORTEUR"), ("SEMI", "SEMI-REMORQUE"), ("CIT", "CITERNE")],
    "BAPAFRT": [("ATT", "EN ATTENTE BAP"), ("OK", "BON A PAYER"), ("REF", "REFUSE")],
}


def random_license_plate(random_generator):
    letters = "ABCDEFGHJKLMNPQRSTVWXZ"
    return f"{random_generator.choice(letters)}{random_generator.choice(letters)}-{random_generator.randint(100, 999)}-{random_generator.choice(letters)}{random_generator.choice(letters)}"


class Dims:
    """Référentiels courants + historique des changements à émettre par mois."""

    def __init__(self, config, schema, filler, random_generator):
        self.config, self.schema, self.filler, self.random_generator = config, schema, filler, random_generator
        self.rows = {}           # table -> {pk_tuple: row}
        self.changed = {}        # table -> {pk_tuple: row} (à émettre à la prochaine extraction)
        self.pools = filler.pools
        self.lstv_ids = {}
        self._id_counters = {"CLT": 10000, "AGEN": 1000, "TRAC": 3000, "REMQ": 5000, "SOC": 200}

    def _put(self, table, row, reference_date, fill_missing_columns=True):
        if fill_missing_columns:
            self.filler.fill(table, row, self.random_generator, reference_date)
        primary_key = tuple(row[c] for c in self.schema[table].pk)
        self.rows.setdefault(table, {})[primary_key] = row
        self.changed.setdefault(table, {})[primary_key] = row
        return row

    def pop_changes(self):
        changes, self.changed = self.changed, {}
        return changes

    def refresh_pools(self, reference_date):
        rows = self.rows
        active_keys = lambda table, row_filter=lambda row: True: [key[0] for key, row in rows.get(table, {}).items() if row.get("UTILE") != "N" and row_filter(row)]
        self.pools.update({
            "CLTS": active_keys("CLTS", lambda row: row["DTAPP"] <= reference_date),
            "AGEN": active_keys("AGEN"),
            "COND": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "CO"),
            "SEDENT": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "EX"),
            "COMM": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "CM"),
            "TRAC": active_keys("TRAC", lambda row: row["DTDEB"] <= reference_date),
            "REMQ": active_keys("REMQ", lambda row: row["DTDEB"] <= reference_date),
            "AFFRETE": active_keys("SCTE", lambda row: row["FM0_TSP"] == "AFF"),
            "SOC_INT": ["61"],
            "PROD": active_keys("PROD"), "ACTI": active_keys("ACTI"), "PRST": active_keys("PRST"),
            "TITR": [key[0] for key in rows["TITR"]], "AGCE": [agency[0] for agency in AGENCES if agency[0] != "07"],
            "COM": [key[0] for key in rows["COM"]], "R119": [key[0] for key in rows["R119"]],
            "MTFA": [key[0] for key in rows["MTFA"]], "LITG": [key[0] for key in rows["LITG"]],
            "LITG_NAT": [key[0] for key in rows["LITG_NAT"]],
        })
        self.pools["LSTV_ANY"] = list(self.lstv_ids.values())
        self.cities_by_cp = {row["CP"]: row for row in rows["COM"].values()}

    def build_initial(self):
        config, random_generator, start_date = self.config, self.random_generator, self.config.start
        for country_code, label, iso_alpha3, iso_alpha2 in [(250, "FRANCE", "FRA", "FR"), (756, "SUISSE", "SUI", "CH"), (380, "ITALIE", "ITA", "IT"),
                                                            (276, "ALLEMAGNE", "ALL", "DE"), (56, "BELGIQUE", "BEL", "BE"), (724, "ESPAGNE", "ESP", "ES"),
                                                            (442, "LUXEMBOURG", "LUX", "LU"), (40, "AUTRICHE", "AUT", "AT")]:
            self._put("PAYS", {"PAYS": country_code, "LIB": label, "ABRG": iso_alpha3, "ISO3166_ALPHA2": iso_alpha2, "TN_PAYS_NUMBER": country_code}, start_date)
        for city_index, (postal_code, city_name, department) in enumerate(CITIES):
            self._put("COM", {"CLECOM": 10000 + city_index, "PAYS": 250, "REGD": int(department) if department.isdigit() else None, "CP": postal_code,
                              "INSEE": f"{department}{random_generator.randint(1, 999):03d}", "VILLE": city_name, "UTILE": "O", "LIBPAYS": "FRANCE"}, start_date)
        for city_index, (postal_code, city_name, country_code) in enumerate(FOREIGN):
            self._put("COM", {"CLECOM": 19000 + city_index, "PAYS": country_code, "CP": postal_code, "VILLE": city_name, "UTILE": "O",
                              "LIBPAYS": {756: "SUISSE", 380: "ITALIE", 276: "ALLEMAGNE"}[country_code]}, start_date)
        next_lstv_id = 100
        for prefix, items in LSTV.items():
            for keyword, label in items:
                self.lstv_ids[(prefix, keyword)] = next_lstv_id
                self._put("LSTV", {"ID_LSTV": next_lstv_id, "PREF": prefix, "MOTCLE": keyword, "LIB": label, "IMG": None, "ISOMP": 1}, start_date)
                next_lstv_id += 1
        families = {("ACT", activity[2], activity[3]) for activity in ACTIVITES} | {("APT", "TR", "LT"), ("APT", "TR", "MA"), ("APT", "TR", "SV"),
                                                                                    ("CVO", "CV", "TR"), ("CVO", "CV", "SR"), ("CVO", "CV", "PO"),
                                                                                    ("FRT", "TR", "LT"), ("FRT", "TR", "MA"), ("FRT", "TX", "GZ"), ("FRT", "RM", "CO")}
        for prefix, family_level_0, family_level_1 in sorted(families):
            self._put("FAMI", {"PREF": prefix, "FM0": family_level_0, "FM1": family_level_1, "LIB": f"FAMILLE {prefix} {family_level_0}-{family_level_1}", "MOTCLE": family_level_0}, start_date)
        for prefix, family_level_0, family_level_1, family_level_2, label in [("TEC", "TR", "4X2", "440", "TRACTEUR 4X2 440CV"), ("TEC", "TR", "4X2", "480", "TRACTEUR 4X2 480CV"),
                                                                              ("TEC", "TR", "6X4", "520", "TRACTEUR 6X4 520CV"), ("TEC", "SR", "CIT", "30M", "SEMI CITERNE 30M3"),
                                                                              ("TEC", "SR", "BEN", "25M", "SEMI BENNE 25M3"), ("TEC", "SR", "PLA", "13M", "SEMI PLATEAU 13M"),
                                                                              ("TEC", "ENM", "TOU", "08M", "TOUPIE 8M3")]:
            self._put("FTEC", {"PREF": prefix, "FM0": family_level_0, "FM1": family_level_1, "FM2": family_level_2, "LIB": label, "COUTKM": round(random_generator.uniform(.9, 1.6), 3)}, start_date)
        for prefix, type_code, label in [("NCD", "C", "COMMANDE"), ("NCD", "A", "AVOIR"), ("NCD", "H", "HORS FACTURATION"),
                                         ("NCD", "G", "GRATUIT"), ("MRD", "TE", "TELEPHONE"), ("MRD", "ML", "MAIL"), ("MRD", "ED", "EDI"),
                                         ("MRD", "PO", "PORTAIL CLIENT"), ("VEH", "TR", "TRACTEUR"), ("VEH", "SR", "SEMI-REMORQUE"),
                                         ("VEH", "PO", "PORTEUR"), ("AGE", "CO", "CONDUCTEUR"), ("AGE", "EX", "EXPLOITANT"),
                                         ("AGE", "CM", "COMMERCIAL"), ("NCH", "Q", "QUALIMAT"), ("VOY", "N", "NORMAL"), ("VOY", "R", "RETOUR")]:
            self._put("TYPC", {"PREF": prefix, "TYPC": type_code, "LIB": label, "IMG": None}, start_date)
        for title_code, label in [("T01", "TRANSPORT"), ("T02", "TRANSPORT + TAXES"), ("T03", "PRESTATIONS ANNEXES"),
                                  ("T04", "LOCATION"), ("T05", "REFACTURATION"), ("T06", "DIVERS")]:
            self._put("TITR", {"TITR": title_code, "LIB": label}, start_date)
        for vat_code, label, vat_rate in [(1, "TVA 20%", .2), (2, "TVA 10%", .1), (3, "TVA 5.5%", .055), (8, "AUTOLIQUID.", 0.0), (9, "EXONERE", 0.0)]:
            self._put("R119", {"CODE": vat_code, "LIBELLE": label, "TAUX": vat_rate, "TAUX2": vat_rate * 100, "EXIGIBILITE": "D",
                               "DTDEB": date(2014, 1, 1), "NOTE": None}, start_date)
        for mtfa_id, (label, mtfa_type) in enumerate([("ANNULATION CLIENT", 1), ("DOUBLON DE SAISIE", 1), ("ERREUR DE SAISIE", 1),
                                                      ("METEO / CHANTIER ARRETE", 2), ("PAS DE MOYEN DISPONIBLE", 2), ("REPORT CLIENT", 2),
                                                      ("PANNE CENTRALE CLIENT", 2), ("GREVE / BLOCAGE", 2)], 1):
            self._put("MTFA", {"ID_MTFA": mtfa_id, "MTFA_LIB": label, "MTFA_TYPE": mtfa_type}, start_date)
        for litigation_code, label in [("RET", "RETARD LIVRAISON"), ("AVA", "AVARIE MARCHANDISE"), ("MAN", "MANQUANT"), ("FAC", "ERREUR FACTURATION"),
                                       ("ATT", "TEMPS D'ATTENTE"), ("POL", "POLLUTION PRODUIT"), ("CASS", "CASSE MATERIEL CLIENT"), ("ADR", "ERREUR ADRESSE")]:
            self._put("LITG", {"LITG": litigation_code, "LIB": label}, start_date)
        for nature_code, label in [("CLI", "LITIGE CLIENT"), ("AFF", "LITIGE AFFRETE"), ("INT", "LITIGE INTERNE"), ("ASS", "SINISTRE ASSURANCE")]:
            self._put("LITG_NAT", {"NATURE": nature_code, "LIB": label, "COMMENTAIRE": None, "UTILE": "O"}, start_date)
        for activity_code, label, family_level_0, family_level_1, _ in ACTIVITES:
            self._put("ACTI", {"ACTI": activity_code, "LIB": label, "FM0_AMT": family_level_0, "FM1_AMT": family_level_1, "UTILE": "N" if activity_code == "OLD" else "O"}, start_date)
        self.prod_by_acti = {}
        product_counter = 0
        for activity_code, prods in PRODUITS.items():
            unit = next(activity[4] for activity in ACTIVITES if activity[0] == activity_code)
            for product_name in prods:
                ean = f"{3760000000000 + product_counter * 7:013d}"
                product_counter += 1
                self._put("PROD", {"EAN": ean, "DESIGN": product_name, "UNITE": {"T": "TO", "M3": "M3", "PA": "PA", "H": "HE"}[unit], "FM0_SPT": activity_code, "FM1_SPT": "STD",
                                   "UTILE": "N" if activity_code == "OLD" else "O", "DTAPP": date(2012, 1, 1) + timedelta(days=random_generator.randint(0, 3000)),
                                   "LAVAGE_NECESSAIRE": 1 if activity_code in ("BPE", "ENR") else 0}, start_date)
                self.prod_by_acti.setdefault(activity_code, []).append(ean)
        for service_code, label in PRESTATIONS:
            self._put("PRST", {"PRST": service_code, "LIB": label, "FM0_APT": "TR", "FM1_APT": "MA" if service_code in ("MAN", "ATT", "POMP") else "LT",
                               "UTILE": "O", "ACTI": None, "EAN": None}, start_date)
        self._put("SCTE", {"SOC": "61", "ENS1": "SOCIETE TRANSPORT DEMO", "PAYS": 250, "CP": "73000", "VILLE": "CHAMBERY",
                           "FM0_TSP": "INT", "FM0_ENT": "GRP", "UTILE": "O", "DEVISE": "EUR", "WFPRIXAFF": 0}, start_date)
        self._put("SCTE", {"SOC": "TLS", "ENS1": "FOURNISSEUR PAR DEFAUT", "PAYS": 250, "FM0_TSP": "DEF", "UTILE": "O",
                           "DEVISE": "EUR", "WFPRIXAFF": 0}, start_date)
        for _ in range(70):
            self.new_affrete(start_date, initial=True)
        for _ in range(380):
            self.new_agent(start_date, "CO", initial=True)
        for _ in range(70):
            self.new_agent(start_date, "EX", initial=True)
        for _ in range(25):
            self.new_agent(start_date, "CM", initial=True)
        for _ in range(300):
            self.new_vehicle("TRAC", start_date, initial=True)
        for _ in range(380):
            self.new_vehicle("REMQ", start_date, initial=True)
        self.refresh_pools(start_date)
        for _ in range(1300):
            self.new_client(start_date, initial=True)
        self.refresh_pools(start_date)

    def _city(self):
        return self.random_generator.choice(list(self.rows["COM"].values())[:len(CITIES)])

    def new_client(self, creation_date, initial=False):
        random_generator = self.random_generator
        self._id_counters["CLT"] += 1
        client_code = f"C{self._id_counters['CLT']}"
        city = self._city()
        name = f"{random_generator.choice(CLT_PREF)} {random_generator.choice(NOMS)} {random_generator.choice(CLT_SUFF)}".strip()
        siren = f"{random_generator.randint(100000000, 999999999)}"
        nic = f"{random_generator.randint(10, 99999):05d}"
        approval_date = (date(2005, 1, 1) + timedelta(days=random_generator.randint(0, 6500))) if initial else creation_date
        if approval_date > self.config.start and initial:
            approval_date = self.config.start - timedelta(days=random_generator.randint(1, 2000))
        is_group_member = random_generator.random() < .08
        row = {"CLT": client_code, "MOTCLE": name[:12], "ENS1": name[:40], "ADR1": f"{random_generator.randint(1, 250)} {random_generator.choice(STREETS)}",
               "CP": city["CP"], "VILLE": city["VILLE"], "PAYS": 250, "CLECOM": city["CLECOM"], "REGION": None,
               "TELPH": f"04 {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)}",
               "ACOM": random_generator.choice(self.pools.get("COMM") or ["CM000"]), "MODRGT": random_generator.choice([1, 2, 3]),
               "DELRGT": random_generator.choice([30, 45, 60]), "FAC_CLT": client_code, "RGT_CLT": client_code, "DTAPP": approval_date,
               "FM0_TCL": random_generator.choice(["IND", "NEG", "BTP", "COL"]), "FM1_TCL": random_generator.choice(["01", "02", "03"]),
               "FM0_SCL": random_generator.choice(["GC", "PME", "TPE"]), "FM1_SCL": "00", "FM0_ENT": "GRP" if is_group_member else "HGR",
               "FM1_ENT": "00", "FM0_COM": "411", "FM1_COM": "000", "ICG": f"411{random_generator.randint(10000, 99999)}",
               "NII": f"FR{random_generator.randint(10, 99)}{siren}", "SIRET": siren + nic, "SIREN": siren, "NIC": nic,
               "IBAN": "FR76" + "".join(random_generator.choice(string.digits) for _ in range(23)), "BIC": "DEMOFRPPXXX",
               "UTILE": "O", "DTMODIF": creation_date, "ACTIVER_ADR_MANUELLE": 0, "SOCF": "61", "ACTI": None, "EAN": None,
               "PRST": None, "DVFAC": "EUR", "LANGUE": "FR"}
        row["_AGCE"] = random_generator.choice([a[0] for a in AGENCES if a[0] != "07"])
        row["_W"] = random_generator.paretovariate(1.3)       # poids commercial (peu de gros clients, beaucoup de petits)
        if random_generator.random() < .1 and len(self.rows.get("CLTS", {})) > 20:   # client payé par un autre (siège)
            other = random_generator.choice(list(self.rows["CLTS"].values()))
            row["RGT_CLT"] = row["SIEGE_CLT"] = other["CLT"]
        if random_generator.random() < .04:
            self._put("CLCM", {"CLT": client_code, "DTDEB": max(approval_date, date(2022, 1, 1)), "DTFIN": date(2027, 12, 31),
                               "REFCONTRAT": f"MANDAT-{client_code}"}, creation_date)
        return self._put("CLTS", row, creation_date)

    def new_affrete(self, creation_date, initial=False):
        random_generator = self.random_generator
        self._id_counters["SOC"] += 1
        company_code = f"A{self._id_counters['SOC']}"
        city = self._city()
        name = f"TRANSPORTS {random_generator.choice(NOMS)}" if random_generator.random() < .7 else f"{random_generator.choice(NOMS)} LOGISTIQUE"
        row = {"SOC": company_code, "ENS1": name, "ADR1": f"{random_generator.randint(1, 120)} {random_generator.choice(STREETS)}", "CP": city["CP"],
               "VILLE": city["VILLE"], "PAYS": 250, "CLECOM": city["CLECOM"], "FM0_TSP": "AFF", "FM1_TSP": random_generator.choice(["01", "02"]),
               "FM0_ENT": "HGR", "FM1_ENT": "00", "UTILE": "O", "DEVISE": "EUR", "SIREN": f"{random_generator.randint(100000000, 999999999)}",
               "NIC": f"{random_generator.randint(10, 999):05d}", "DTAPP": creation_date if not initial else date(2010, 1, 1) + timedelta(days=random_generator.randint(0, 4500)),
               "WFPRIXAFF": 0, "AFFRETE": company_code, "LICENCE": f"LIC{random_generator.randint(10000, 99999)}"}
        row["_W"] = random_generator.paretovariate(1.5)
        self._put("SCTE", row, creation_date)
        if random_generator.random() < .35:
            self._put("SCCM", {"SOC": company_code, "DTDEB": max(row["DTAPP"], date(2022, 1, 1)), "DTFIN": date(2027, 6, 30),
                               "REFCONTRAT": f"MDT-{company_code}"}, creation_date)
        if random_generator.random() < .6:
            self._put("PSTE", {"SOC": company_code, "PREF": "CP", "MOTCLE": "DASHDOC", "VALEUR1": random_generator.choice([0, 1]), "VALEUR2": None}, creation_date)
        return row

    def new_agent(self, creation_date, agent_type, initial=False):
        random_generator = self.random_generator
        self._id_counters["AGEN"] += 1
        code = f"{agent_type}{self._id_counters['AGEN']}"
        city = self._city()
        first_name, last_name = random_generator.choice(PRENOMS), random_generator.choice(NOMS)
        start_date = (date(1998, 1, 1) + timedelta(days=random_generator.randint(0, 9000))) if initial else creation_date
        if start_date > self.config.start and initial:
            start_date = self.config.start - timedelta(days=random_generator.randint(30, 3000))
        row = {"AGEN": code, "SOCEMP": "61", "SOCUTI": "61", "TYPC_AGE": agent_type, "NOM": last_name, "PRENOM": first_name,
               "ADR1": f"{random_generator.randint(1, 90)} {random_generator.choice(STREETS)}", "CP": city["CP"], "VILLE": city["VILLE"], "PAYS": 250,
               "TELPH": f"06 {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)}",
               "DTN": date(1960, 1, 1) + timedelta(days=random_generator.randint(0, 14000)), "DTDEB": start_date, "DTFIN": None,
               "NUMPERM": f"{random_generator.randint(10, 99)}{random_generator.choice('ABCDEFGH')}{random_generator.randint(100000, 999999)}" if agent_type == "CO" else None,
               "DTPERM": creation_date + timedelta(days=random_generator.randint(200, 3000)) if agent_type == "CO" else None,
               "NUMPAS": f"{random_generator.randint(10, 99)}{random_generator.choice('ABCDE')}{random_generator.choice('ABCDE')}{random_generator.randint(10000, 99999)}" if random_generator.random() < .3 else None,
               "EMAIL": f"{first_name.lower()}.{last_name.lower()}@exemple-satm.test", "UTILE": "O",
               "AGCE_DEF": random_generator.choice([a[0] for a in AGENCES if a[0] != "07"]), "CLECOM": city["CLECOM"], "IS_USER": 1 if agent_type != "CO" else 0}
        return self._put("AGEN", row, creation_date)

    def new_vehicle(self, table, creation_date, initial=False):
        random_generator = self.random_generator
        key = "TRAC" if table == "TRAC" else "REMQ"
        self._id_counters[key] += 1
        code = f"{key[0]}{self._id_counters[key]}"
        start_date = (date(2014, 1, 1) + timedelta(days=random_generator.randint(0, 3200))) if initial else creation_date
        if start_date > self.config.start and initial:
            start_date = self.config.start - timedelta(days=random_generator.randint(30, 2500))
        row = {key: code, "MOTCLE": random_license_plate(random_generator), "TYPC_VEH": "TR" if table == "TRAC" else "SR", "DTDEB": start_date, "DTFIN": None,
               "SOCPRO": "61", "SOCUTI": "61", "DTIMMA": start_date - timedelta(days=random_generator.randint(0, 60)),
               "MARQUE": random_generator.choice(["MARQUE-A", "MARQUE-B", "MARQUE-C", "MARQUE-D"]),
               "ENERGIE": random_generator.choice(["GO", "GO", "GO", "GNL", "B100", "HVO"]), "UTILE": "O", "HORSPARC": "N",
               "SUSPENSION": 0, "FM0_CVO": "CV", "FM1_CVO": "TR" if table == "TRAC" else "SR", "PARC": None,
               "LSTV_PARC_TYPEVEHL": self.lstv_ids[("PARC_TYPEVEHL", "TRACT" if table == "TRAC" else random_generator.choice(["SEMI", "CIT"]))],
               "IMMAW": None, "CATH": None}
        if table == "TRAC":
            row.update({"FM0_TRA": "TR", "FM1_TRA": random_generator.choice(["4X2", "4X2", "6X4"]), "FM2_TRA": random_generator.choice(["440", "480", "520"]),
                        "CG_V7_CO2": round(random_generator.uniform(700, 900), 2), "CLASSE_EURO": random_generator.choice(["EURO 6", "EURO 6", "EURO 5"])})
        else:
            row.update({"FM0_REM": random_generator.choice(["SR", "ENM"]), "FM1_REM": random_generator.choice(["CIT", "BEN", "PLA", "TOU"]), "FM2_REM": "00"})
        row["_AGCE"] = random_generator.choice([a[0] for a in AGENCES if a[0] != "07"])
        return self._put(table, row, creation_date)

    def evolve(self, year, month, month_start):
        """Changements du mois : nouveaux éléments, départs, modifications d'attributs."""
        random_generator = self.random_generator
        rows = self.rows
        for _ in range(random_generator.randint(8, 18)):                 # croissance du portefeuille client
            self.new_client(month_start + timedelta(days=random_generator.randint(0, 27)))
        for row in random_generator.sample(list(rows["CLTS"].values()), 12):  # SCD : déménagement / changement de commercial / catégorie
            change_type = random_generator.choice(["ADR", "ACOM", "TCL", "NOM", "INACTIF"])
            if change_type == "ADR":
                city = self._city()
                row.update({"ADR1": f"{random_generator.randint(1, 250)} {random_generator.choice(STREETS)}", "CP": city["CP"], "VILLE": city["VILLE"], "CLECOM": city["CLECOM"]})
            elif change_type == "ACOM" and self.pools.get("COMM"):
                row["ACOM"] = random_generator.choice(self.pools["COMM"])
            elif change_type == "TCL":
                row["FM0_TCL"] = random_generator.choice(["IND", "NEG", "BTP", "COL"])
            elif change_type == "NOM":
                row["ENS1"] = (row["ENS1"].replace(" SARL", " SAS") if " SARL" in row["ENS1"] else row["ENS1"] + " GROUPE")[:40]
            elif row["_W"] < 2:
                row["UTILE"] = "N"
            row["DTMODIF"] = month_start
            self.changed.setdefault("CLTS", {})[(row["CLT"],)] = row
        active_drivers = [row for row in rows["AGEN"].values() if row["TYPC_AGE"] == "CO" and row["UTILE"] == "O"]
        for row in random_generator.sample(active_drivers, random_generator.randint(2, 5)):      # départs conducteurs
            row.update({"UTILE": "N", "DTFIN": month_start + timedelta(days=random_generator.randint(0, 27))})
            self.changed.setdefault("AGEN", {})[(row["AGEN"],)] = row
        for _ in range(random_generator.randint(2, 6)):                  # embauches
            self.new_agent(month_start + timedelta(days=random_generator.randint(0, 27)), random_generator.choices(["CO", "EX", "CM"], [85, 12, 3])[0])
        for table, key in (("TRAC", "TRAC"), ("REMQ", "REMQ")):
            active_rows = [row for row in rows[table].values() if row["UTILE"] == "O"]
            for row in random_generator.sample(active_rows, random_generator.randint(2, 5)):    # sorties de parc / réaffectation d'agence
                if random_generator.random() < .6:
                    row.update({"UTILE": "N", "DTFIN": month_start + timedelta(days=random_generator.randint(0, 27))})
                else:
                    row["_AGCE"] = random_generator.choice([a[0] for a in AGENCES if a[0] != "07"])
                    row["SUSPENSION"] = random_generator.choice([0, 1])
                self.changed.setdefault(table, {})[(row[key],)] = row
            for _ in range(random_generator.randint(2, 6)):
                self.new_vehicle(table, month_start + timedelta(days=random_generator.randint(0, 27)))
        if random_generator.random() < .5:
            self.new_affrete(month_start)
        if random_generator.random() < .3:
            active_subcontractors = [row for row in rows["SCTE"].values() if row["FM0_TSP"] == "AFF" and row["UTILE"] == "O"]
            row = random_generator.choice(active_subcontractors)
            row["UTILE"] = "N"
            self.changed.setdefault("SCTE", {})[(row["SOC"],)] = row
        if year == 2025 and month == 6:                            # nouvelle prestation au catalogue
            self._put("PRST", {"PRST": "BAS", "LIB": "TRANSPORT BAS CARBONE", "FM0_APT": "TR", "FM1_APT": "LT", "UTILE": "O",
                               "ACTI": None, "EAN": None}, month_start)
        if year == 2024 and month == 1:                            # libellé modifié (SCD type 1)
            row = rows["TITR"][("T06",)]
            row["LIB"] = "DIVERS / REFACTURATIONS"
            self.changed.setdefault("TITR", {})[("T06",)] = row
        self.refresh_pools(month_start)
