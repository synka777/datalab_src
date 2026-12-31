# ============================================================================
# FICHIER : dims.py  -  LES RÉFÉRENTIELS (LE "DÉCOR" STABLE DU PROJET)
# ----------------------------------------------------------------------------
# Rôle dans le projet : fabriquer et faire vivre tout ce qui change PEU : clients, agents,
# produits, activités, prestations. Les codes des autres tables (véhicules, affrétés, listes)
# sont de simples listes internes.
#   - build_initial()  : crée l'état du 1er janvier 2023 (la "photo" de départ).
#   - evolve()         : chaque mois, fait bouger ce décor (nouveaux clients, départs de
#                        conducteurs, déménagements...). Ces changements sont écrits en fichiers
#                        "delta" : c'est la matière pour démontrer les SCD (historisation).
#   - refresh_pools()  : tient à jour les "réservoirs" de clés valides utilisés par values.py
#                        et facts.py pour que les liens entre tables soient cohérents.
# Les villes et codes postaux sont réels (donnée publique) ; tout le reste est inventé.
# Les attributs commençant par "_" (ex. _AGCE, _W) sont internes au générateur : ils ne sont
# jamais écrits dans les fichiers.
# ============================================================================

"""Dimensions (référentiels OMP) : génération initiale + évolutions mensuelles (SCD).

Toutes les valeurs sont fictives. Les villes / codes postaux sont réels (donnée publique).
"""
# (Importé mais le hasard utilisé ici vient de l'objet random_generator passé en paramètre.)
import random
# Contient les chiffres "0123456789", utilisés pour fabriquer les IBAN.
import string
from datetime import date, timedelta

# (CP, VILLE, département) - communes réelles, données publiques
# Communes françaises RÉELLES : (code postal, ville, département). Elles servent d'adresses aux clients, agents et chantiers (région Auvergne-Rhône-Alpes, Provence, Bourgogne...).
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
# Quelques villes étrangères (Genève, Turin, Milan, Fribourg...) : (code postal, ville, code pays) pour les livraisons internationales.
FOREIGN = [("1201", "GENEVE", 756), ("1003", "LAUSANNE", 756), ("10121", "TORINO", 380),
           ("11100", "AOSTA", 380), ("20121", "MILANO", 380), ("79098", "FREIBURG", 276)]

# Les agences de l'entreprise : (code, ville, code postal). L'agence "07" est l'AGENCE TECHNIQUE : règle métier, elle doit être exclue des analyses (le pipeline doit la filtrer).
AGENCES = [("01", "CHAMBERY", "73000"), ("02", "GRENOBLE", "38000"), ("03", "LYON", "69007"),
           ("04", "ANNECY", "74000"), ("05", "VALENCE", "26000"), ("06", "MARSEILLE", "13015"),
           ("08", "DIJON", "21000"), ("09", "CLERMONT-FERRAND", "63000"), ("10", "SAINT-ETIENNE", "42000"),
           ("07", "AGENCE TECHNIQUE", "73000")]     # 07 = agence technique exclue par les règles métier

# Liste de prénoms inventés, utilisée pour les noms d'agents.
PRENOMS = ("JEAN PIERRE LUC MARC PAUL ANNE JULIE THOMAS NICOLAS SOPHIE KARIM LEA HUGO ELODIE YANN "
           "MEHDI CLAIRE ANTOINE JULIEN SARAH KEVIN LAURA MATHIS INES DAVID SAMIR CAMILLE ROMAIN "
           "MANON FABIEN SYLVAIN AURELIE CEDRIC NADIA BRUNO VINCENT CHLOE OLIVIER EMMA ALEXIS").split()
# Liste de noms de famille INVENTÉS (aucun nom de personne réelle).
NOMS = ("MORVELLAN CASTAGNET BRIZOLLE DUFAUX VERNOTTE PELLISSARD GALMICHE BOURDILLAT CHAPOTON "
        "FERRANDIN LACOSTERE MARGERAZ PONCELIN QUINTARD ROUVELLET SAVOYAZ TERRANDIN VAUCHERET "
        "ARMANDET BELLEVAUX COLLOMBIN DAVOINE ESPINASSE FOURNEYRON GUILLERMIN HUMBERTAZ JACQUEMOD "
        "LOMBARDET MOLLARDIN NOVARINA OLLIVIER PERRISSIN REYMONDAZ SIBUETTE TOURNIER-VAL VIBERTAZ "
        "ZANOLLI BERTHELAZ CHEVALLAY DEPOMMIER").split()
# Début des noms d'entreprises clientes (BETONS, CARRIERES, TRAVAUX PUBLICS...).
CLT_PREF = ["BETONS", "CARRIERES", "TRAVAUX PUBLICS", "MATERIAUX", "CONSTRUCTIONS", "PREFA",
            "NEGOCE", "TERRASSEMENTS", "BATIMENT", "CENTRALE BPE", "ENROBES", "MACONNERIE"]
# Fin des noms d'entreprises (SAS, SARL, & FILS...).
CLT_SUFF = ["SAS", "SARL", "SA", "& FILS", "ET CIE", "GROUPE", ""]
STREETS = ["RUE DES ARTISANS", "AVENUE DE LA GARE", "ZA DES PRES", "ROUTE NATIONALE", "CHEMIN DU STADE",
           "ZI LES ILES", "RUE DU MOULIN", "ALLEE DES CEDRES", "PARC D'ACTIVITES DU LAC", "RUE DE L'INDUSTRIE"]

# Activités de transport : (code, libellé, famille, sous-famille, unité de mesure). T = tonne, M3 = mètre cube, PA = palette, H = heure.
ACTIVITES = [("BPE", "TRANSPORT BETON PRET EMPLOI", "VR", "BE", "M3"), ("GRA", "TRANSPORT GRANULATS", "VR", "GR", "T"),
             ("CIM", "TRANSPORT CIMENT VRAC", "CI", "PU", "T"), ("CIS", "TRANSPORT CIMENT SAC", "PL", "PA", "PA"),
             ("PAL", "TRANSPORT PALETTES", "PL", "PA", "PA"), ("ENR", "TRANSPORT ENROBES", "VR", "EN", "T"),
             ("TER", "TRANSPORT DEBLAIS TERRES", "VR", "TE", "T"), ("CEN", "TRANSPORT CENDRES", "CI", "PU", "T"),
             ("CHX", "TRANSPORT CHAUX", "CI", "PU", "T"), ("BIG", "TRANSPORT BIG-BAGS", "PL", "PA", "PA"),
             ("LOC", "LOCATION AVEC CHAUFFEUR", "LC", "JR", "H"), ("NAV", "NAVETTE INTER-SITES", "VR", "GR", "T"),
             ("OLD", "ACTIVITE HISTORIQUE", "VR", "GR", "T")]
# Poids de chaque activité dans les commandes : le ciment vrac pèse 22, les granulats 18, le béton 14... "OLD" = 0 (activité historique qui n'est plus utilisée).
ACTI_WEIGHTS = {"BPE": 14, "GRA": 18, "CIM": 22, "CIS": 6, "PAL": 7, "ENR": 6, "TER": 8, "CEN": 3,
                "CHX": 3, "BIG": 3, "LOC": 4, "NAV": 6, "OLD": 0}
# Produits transportés, par activité (BETON C25/30, SABLE 0/4, CIMENT CEM II...).
PRODUITS = {"BPE": ["BETON C20/25", "BETON C25/30", "BETON C30/37", "BETON FIBRE", "BETON AUTOPLACANT"],
            "GRA": ["SABLE 0/4", "GRAVIER 4/10", "GRAVIER 10/20", "TOUT-VENANT 0/31.5", "BALLAST 31.5/50"],
            "CIM": ["CIMENT CEM I 52.5", "CIMENT CEM II 42.5", "CIMENT CEM III", "CIMENT PROMPT"],
            "CIS": ["CIMENT CEM II SAC 35KG", "CIMENT BLANC SAC 25KG"], "PAL": ["PALETTE BLOCS", "PALETTE BORDURES", "PALETTE PAVES"],
            "ENR": ["ENROBE BBSG 0/10", "GRAVE BITUME"], "TER": ["TERRE VEGETALE", "DEBLAIS INERTES"],
            "CEN": ["CENDRES VOLANTES"], "CHX": ["CHAUX VIVE", "CHAUX HYDRAULIQUE"], "BIG": ["BIG-BAG MORTIER"],
            "LOC": ["PRESTATION HORAIRE"], "NAV": ["CLINKER", "CALCAIRE CONCASSE"], "OLD": ["PRODUIT ANCIEN"]}
# Types de prestations facturables : transport complet, partiel, navette, manutention, attente
PRESTATIONS = [("TL", "TRANSPORT COMPLET"), ("TP", "TRANSPORT PARTIEL"), ("NAV", "NAVETTE"),
               ("MAN", "MANUTENTION"), ("ATT", "ATTENTE FACTUREE"), ("POMP", "POMPAGE"), ("URG", "LIVRAISON URGENTE")]

# Listes de codes internes, rangées par préfixe.
LSTV = {  # PREF -> [MOTCLE]
    # Statuts d'une commande (identifiants 100 à 105).
    "DASH": ["CREE", "PLANIF", "ENCOURS", "LIVRE", "CLOT", "ANNUL"],
    # Types de problèmes de voyage : retard, panne, accès impossible... (identifiants 106 à 111).
    "VOYA_PB": ["RETARD", "PANNE", "ACCES", "REFUS", "DOC", "QTE"],
}

# Codes qui renvoient à des tables hors périmètre : de simples listes suffisent.
# 300 tracteurs, 380 remorques, 70 transporteurs sous-traitants (affrétés).
TRACTEURS = [f"T{3001 + i}" for i in range(300)]
REMORQUES = [f"R{5001 + i}" for i in range(380)]
AFFRETES = [f"A{201 + i}" for i in range(70)]


# L'objet qui contient tous les référentiels et les fait évoluer. Un seul exemplaire, créé par generate.py.
class Dims:
    """Référentiels courants + historique des changements à émettre par mois."""

    # Constructeur : configuration, plan des tables, remplisseur de colonnes, hasard.
    def __init__(self, config, schema, filler, random_generator):
        self.config, self.schema, self.filler, self.random_generator = config, schema, filler, random_generator
        self.rows = {}           # table -> {pk_tuple: row}
        self.changed = {}        # table -> {pk_tuple: row} (à émettre à la prochaine extraction)
        # Les "réservoirs" de clés valides, partagés avec values.py et facts.py.
        self.pools = filler.pools
        # Identifiant de chaque code de liste : {("DASH", "CREE"): 100, ...}.
        keywords = [(prefix, keyword) for prefix, items in LSTV.items() for keyword in items]
        self.lstv_ids = {key: 100 + index for index, key in enumerate(keywords)}
        # Compteurs pour numéroter les clients et les agents.
        self._id_counters = {"CLT": 10000, "AGEN": 1000}
        # Communes (françaises puis étrangères) : elles servent aux adresses, elles ne sont pas écrites en table.
        self.cities = [{"CLECOM": 10000 + i, "PAYS": 250, "CP": postal_code, "VILLE": name} for i, (postal_code, name, _) in enumerate(CITIES)]
        self.cities += [{"CLECOM": 19000 + i, "PAYS": country, "CP": postal_code, "VILLE": name} for i, (postal_code, name, country) in enumerate(FOREIGN)]
        # Pour retrouver une commune à partir de son code postal.
        self.cities_by_cp = {city["CP"]: city for city in self.cities}

    # ---------------------------------------------------------------- helpers
    # Enregistre UNE ligne de référentiel : complète ses colonnes, la range dans rows et la signale comme "changée".
    def _put(self, table, row, reference_date, fill_missing_columns=True):
        if fill_missing_columns:
            # On complète toutes les colonnes que le métier n'a pas fixées (values.py).
            self.filler.fill(table, row, self.random_generator, reference_date)
        # La clé primaire de cette ligne (valeurs des colonnes de clé).
        primary_key = tuple(row[c] for c in self.schema[table].pk)
        # On range la ligne dans la base en mémoire (remplace la version précédente si la clé existe déjà).
        self.rows.setdefault(table, {})[primary_key] = row
        self.changed.setdefault(table, {})[primary_key] = row
        return row

    # Récupère les changements accumulés ET remet la liste à zéro. Appelé par generate.py après chaque écriture de fichiers delta.
    def pop_changes(self):
        changes, self.changed = self.changed, {}
        return changes

    # Recalcule les réservoirs de clés valides à la date reference_date. Un réservoir ne contient que des éléments ACTIFS (UTILE différent de "N").
    def refresh_pools(self, reference_date):
        rows = self.rows
        # Petit outil : liste des clés actives d'une table, avec un filtre optionnel.
        active_keys = lambda table, row_filter=lambda row: True: [key[0] for key, row in rows.get(table, {}).items() if row.get("UTILE") != "N" and row_filter(row)]
        self.pools.update({
            "CLTS": active_keys("CLTS", lambda row: row["DTAPP"] <= reference_date),
            "AGEN": active_keys("AGEN"),
            "COND": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "CO"),
            "SEDENT": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "EX"),
            "COMM": active_keys("AGEN", lambda row: row["TYPC_AGE"] == "CM"),
            "PROD": active_keys("PROD"), "ACTI": active_keys("ACTI"), "PRST": active_keys("PRST"),
            "AGCE": [agency[0] for agency in AGENCES if agency[0] != "07"],
            "TRAC": TRACTEURS, "REMQ": REMORQUES, "AFFRETE": AFFRETES, "SOC_INT": ["61"],
            "TITR": ["T01", "T02", "T03"], "R119": [1, 2, 3, 8, 9], "MTFA": list(range(1, 9)),
            "COM": [city["CLECOM"] for city in self.cities],
        })
        # Réservoir de tous les identifiants de listes de valeurs (pour les colonnes LSTV_*).
        self.pools["LSTV_ANY"] = list(self.lstv_ids.values())

    # ---------------------------------------------------------------- init
    # Crée l'ÉTAT DE DÉPART (1er jour de la simulation). Appelé une seule fois par generate.py.
    def build_initial(self):
        config, random_generator, start_date = self.config, self.random_generator, self.config.start
        # ACTI / PROD / PRST
        # Table ACTI : les activités ("OLD" est marquée inactive).
        for activity_code, label, family_level_0, family_level_1, _ in ACTIVITES:
            self._put("ACTI", {"ACTI": activity_code, "LIB": label, "FM0_AMT": family_level_0, "FM1_AMT": family_level_1, "UTILE": "N" if activity_code == "OLD" else "O"}, start_date)
        # Annuaire { activité: [codes produits] } : retrouver les produits d'une activité.
        self.prod_by_acti = {}
        # Compteur pour fabriquer des codes EAN (codes-barres) uniques.
        product_counter = 0
        for activity_code, prods in PRODUITS.items():
            unit = next(activity[4] for activity in ACTIVITES if activity[0] == activity_code)
            for product_name in prods:
                # Code EAN fictif de 13 chiffres (préfixe 376 = France).
                ean = f"{3760000000000 + product_counter * 7:013d}"
                product_counter += 1
                # Enregistre le produit : libellé, unité (TO, M3, PA, HE), date de mise en service, lavage nécessaire pour le béton et l'enrobé.
                self._put("PROD", {"EAN": ean, "DESIGN": product_name, "UNITE": {"T": "TO", "M3": "M3", "PA": "PA", "H": "HE"}[unit], "FM0_SPT": activity_code, "FM1_SPT": "STD",
                                   "UTILE": "N" if activity_code == "OLD" else "O", "DTAPP": date(2012, 1, 1) + timedelta(days=random_generator.randint(0, 3000)),
                                   "LAVAGE_NECESSAIRE": 1 if activity_code in ("BPE", "ENR") else 0}, start_date)
                self.prod_by_acti.setdefault(activity_code, []).append(ean)
        for service_code, label in PRESTATIONS:
            self._put("PRST", {"PRST": service_code, "LIB": label, "FM0_APT": "TR", "FM1_APT": "MA" if service_code in ("MAN", "ATT", "POMP") else "LT",
                               "UTILE": "O", "ACTI": None, "EAN": None}, start_date)
        for _ in range(380):
            self.new_agent(start_date, "CO", initial=True)
        for _ in range(70):
            self.new_agent(start_date, "EX", initial=True)
        for _ in range(25):
            self.new_agent(start_date, "CM", initial=True)
        # On met à jour les réservoirs : les clients ont besoin d'un commercial existant pour être créés.
        self.refresh_pools(start_date)
        for _ in range(1300):
            self.new_client(start_date, initial=True)
        # Nouvelle mise à jour des réservoirs, cette fois avec les clients.
        self.refresh_pools(start_date)

    # ---------------------------------------------------------------- créations
    # Tire une commune française au hasard (uniquement les communes françaises, pas les étrangères).
    def _city(self):
        return self.random_generator.choice(self.cities[:len(CITIES)])

    # Crée UN client. initial=True pour le client de départ ; sinon c'est un nouveau client du mois.
    def new_client(self, creation_date, initial=False):
        random_generator = self.random_generator
        self._id_counters["CLT"] += 1
        client_code = f"C{self._id_counters['CLT']}"
        city = self._city()
        # Nom d'entreprise inventé : préfixe + nom de famille + suffixe (ex. "BETONS ROUVELLET SARL").
        name = f"{random_generator.choice(CLT_PREF)} {random_generator.choice(NOMS)} {random_generator.choice(CLT_SUFF)}".strip()
        # Numéro SIREN fictif (9 chiffres).
        siren = f"{random_generator.randint(100000000, 999999999)}"
        # Complément NIC de 5 chiffres pour fabriquer le SIRET.
        nic = f"{random_generator.randint(10, 99999):05d}"
        # Date d'apparition du client : au départ, entre 2005 et 2022 ; pour un nouveau client, la date courante.
        approval_date = (date(2005, 1, 1) + timedelta(days=random_generator.randint(0, 6500))) if initial else creation_date
        # Garde-fou : un client "initial" ne peut pas apparaître après le début de la simulation
        if approval_date > self.config.start and initial:
            approval_date = self.config.start - timedelta(days=random_generator.randint(1, 2000))
        # 8 % des clients appartiennent à un groupe.
        is_group_member = random_generator.random() < .08
        # La fiche client : les colonnes principales sont fixées ici (identité, adresse, règlement)
        row = {"CLT": client_code, "MOTCLE": name[:12], "ENS1": name[:40], "ADR1": f"{random_generator.randint(1, 250)} {random_generator.choice(STREETS)}",
               "CP": city["CP"], "VILLE": city["VILLE"], "PAYS": 250, "CLECOM": city["CLECOM"], "REGION": None,
               # Téléphone fictif.
               "TELPH": f"04 {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)}",
               # Commercial rattaché (tiré dans le réservoir), mode et délai de règlement (30/45/60 jours).
               "ACOM": random_generator.choice(self.pools.get("COMM") or ["CM000"]), "MODRGT": random_generator.choice([1, 2, 3]),
               # Délai de règlement ; la facturation et le règlement pointent vers ce client lui-même.
               "DELRGT": random_generator.choice([30, 45, 60]), "FAC_CLT": client_code, "RGT_CLT": client_code, "DTAPP": approval_date,
               # Catégories client (industriel, négoce, BTP, collectivité...) tirées au hasard.
               "FM0_TCL": random_generator.choice(["IND", "NEG", "BTP", "COL"]), "FM1_TCL": random_generator.choice(["01", "02", "03"]),
               "FM0_SCL": random_generator.choice(["GC", "PME", "TPE"]), "FM1_SCL": "00", "FM0_ENT": "GRP" if is_group_member else "HGR",
               # Codes comptables et fiscaux fictifs.
               "FM1_ENT": "00", "FM0_COM": "411", "FM1_COM": "000", "ICG": f"411{random_generator.randint(10000, 99999)}",
               # N° de TVA, SIRET, SIREN, NIC fictifs.
               "NII": f"FR{random_generator.randint(10, 99)}{siren}", "SIRET": siren + nic, "SIREN": siren, "NIC": nic,
               # IBAN fictif (FR76 + 23 chiffres) et BIC fictif.
               "IBAN": "FR76" + "".join(random_generator.choice(string.digits) for _ in range(23)), "BIC": "DEMOFRPPXXX",
               # Client actif ("O"), date de dernière modification, société, devise et langue.
               "UTILE": "O", "DTMODIF": creation_date, "ACTIVER_ADR_MANUELLE": 0, "SOCF": "61", "ACTI": None, "EAN": None,
               "PRST": None, "DVFAC": "EUR", "LANGUE": "FR"}
        # agence de rattachement (utile pour les faits, non OMP -> attribut privé)
        # Attribut INTERNE (non écrit dans les fichiers) : agence de rattachement. facts.py s'en sert pour répartir les commandes.
        row["_AGCE"] = random_generator.choice([a[0] for a in AGENCES if a[0] != "07"])
        row["_W"] = random_generator.paretovariate(1.3)       # poids commercial (peu de gros clients, beaucoup de petits)
        if random_generator.random() < .1 and len(self.rows.get("CLTS", {})) > 20:   # client payé par un autre (siège)
            other = random_generator.choice(list(self.rows["CLTS"].values()))
            # Et on renseigne le client payeur et le siège.
            row["RGT_CLT"] = row["SIEGE_CLT"] = other["CLT"]
        return self._put("CLTS", row, creation_date)

    # Crée UN agent. agent_type : "CO" conducteur, "EX" exploitant, "CM" commercial. Contient de fausses données PERSONNELLES (RGPD).
    def new_agent(self, creation_date, agent_type, initial=False):
        random_generator = self.random_generator
        self._id_counters["AGEN"] += 1
        code = f"{agent_type}{self._id_counters['AGEN']}"
        city = self._city()
        # Prénom et nom inventés.
        first_name, last_name = random_generator.choice(PRENOMS), random_generator.choice(NOMS)
        # Date d'entrée dans l'entreprise : de 1998 à 2022 au départ ; sinon la date courante.
        start_date = (date(1998, 1, 1) + timedelta(days=random_generator.randint(0, 9000))) if initial else creation_date
        # Garde-fou : pas d'entrée après le début pour un agent "initial"
        if start_date > self.config.start and initial:
            start_date = self.config.start - timedelta(days=random_generator.randint(30, 3000))
        row = {"AGEN": code, "SOCEMP": "61", "SOCUTI": "61", "TYPC_AGE": agent_type, "NOM": last_name, "PRENOM": first_name,
               # Adresse personnelle (donnée à protéger : RGPD)
               "ADR1": f"{random_generator.randint(1, 90)} {random_generator.choice(STREETS)}", "CP": city["CP"], "VILLE": city["VILLE"], "PAYS": 250,
               # Téléphone portable fictif
               "TELPH": f"06 {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)} {random_generator.randint(10, 99)}",
               "DTN": date(1960, 1, 1) + timedelta(days=random_generator.randint(0, 14000)), "DTDEB": start_date, "DTFIN": None,
               # Numéro de permis de conduire et date de validité (uniquement pour les conducteurs)
               "NUMPERM": f"{random_generator.randint(10, 99)}{random_generator.choice('ABCDEFGH')}{random_generator.randint(100000, 999999)}" if agent_type == "CO" else None,
               "DTPERM": creation_date + timedelta(days=random_generator.randint(200, 3000)) if agent_type == "CO" else None,
               # Numéro de passeport (pour 30 % des agents)
               "NUMPAS": f"{random_generator.randint(10, 99)}{random_generator.choice('ABCDE')}{random_generator.choice('ABCDE')}{random_generator.randint(10000, 99999)}" if random_generator.random() < .3 else None,
               # E-mail fictif en @exemple-satm.test
               "EMAIL": f"{first_name.lower()}.{last_name.lower()}@exemple-satm.test", "UTILE": "O",
               # Agence par défaut et indicateur "utilisateur du système" (1 sauf pour les conducteurs).
               "AGCE_DEF": random_generator.choice([a[0] for a in AGENCES if a[0] != "07"]), "CLECOM": city["CLECOM"], "IS_USER": 1 if agent_type != "CO" else 0}
        return self._put("AGEN", row, creation_date)

    # ---------------------------------------------------------------- évolutions mensuelles (SCD)
    # CHAQUE MOIS : fait évoluer le décor. Tout ce qui change ici sera écrit en fichier "delta" mensuel. C'est la matière des SCD.
    def evolve(self, year, month, month_start):
        """Changements du mois : nouveaux éléments, départs, modifications d'attributs."""
        random_generator = self.random_generator
        rows = self.rows
        for _ in range(random_generator.randint(8, 18)):                 # croissance du portefeuille client
            # Avec une date de création répartie dans le mois.
            self.new_client(month_start + timedelta(days=random_generator.randint(0, 27)))
        for row in random_generator.sample(list(rows["CLTS"].values()), 12):  # SCD : déménagement / changement de commercial / catégorie
            # Type de modification : adresse, commercial, catégorie, nom ou passage à inactif.
            change_type = random_generator.choice(["ADR", "ACOM", "TCL", "NOM", "INACTIF"])
            if change_type == "ADR":
                city = self._city()
                row.update({"ADR1": f"{random_generator.randint(1, 250)} {random_generator.choice(STREETS)}", "CP": city["CP"], "VILLE": city["VILLE"], "CLECOM": city["CLECOM"]})
            elif change_type == "ACOM" and self.pools.get("COMM"):
                row["ACOM"] = random_generator.choice(self.pools["COMM"])
            elif change_type == "TCL":
                row["FM0_TCL"] = random_generator.choice(["IND", "NEG", "BTP", "COL"])
            elif change_type == "NOM":
                # "SARL" devient "SAS", ou on ajoute "GROUPE" (le nom reste borné à 40 caractères).
                row["ENS1"] = (row["ENS1"].replace(" SARL", " SAS") if " SARL" in row["ENS1"] else row["ENS1"] + " GROUPE")[:40]
            # Passage à inactif : seulement pour les petits clients (poids inférieur à 2)
            elif row["_W"] < 2:
                # Le client est désactivé (jamais supprimé).
                row["UTILE"] = "N"
            row["DTMODIF"] = month_start
            # On marque la fiche comme "modifiée" : elle sera écrite dans le delta du mois (même clé, nouvelles valeurs).
            self.changed.setdefault("CLTS", {})[(row["CLT"],)] = row
        active_drivers = [row for row in rows["AGEN"].values() if row["TYPC_AGE"] == "CO" and row["UTILE"] == "O"]
        for row in random_generator.sample(active_drivers, random_generator.randint(2, 5)):      # départs conducteurs
            # Ils deviennent inactifs avec une date de fin (base d'une démonstration de purge RGPD à N ans)
            row.update({"UTILE": "N", "DTFIN": month_start + timedelta(days=random_generator.randint(0, 27))})
            self.changed.setdefault("AGEN", {})[(row["AGEN"],)] = row
        for _ in range(random_generator.randint(2, 6)):                  # embauches
            # Surtout des conducteurs (85 %), parfois des exploitants (12 %) ou des commerciaux (3 %).
            self.new_agent(month_start + timedelta(days=random_generator.randint(0, 27)), random_generator.choices(["CO", "EX", "CM"], [85, 12, 3])[0])
        if year == 2025 and month == 6:                            # nouvelle prestation au catalogue
            # Qui sera utilisée par facts.py à partir de cette date.
            self._put("PRST", {"PRST": "BAS", "LIB": "TRANSPORT BAS CARBONE", "FM0_APT": "TR", "FM1_APT": "LT", "UTILE": "O",
                               "ACTI": None, "EAN": None}, month_start)
        # On recalcule les réservoirs de clés valides, car des éléments sont apparus ou ont disparu.
        self.refresh_pools(month_start)
