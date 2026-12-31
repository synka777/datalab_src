# ============================================================================
# FICHIER : facts.py  -  LES COMMANDES ET TOUT CE QUI EN DÉCOULE (CŒUR MÉTIER)
# ----------------------------------------------------------------------------
# Rôle dans le projet : simuler l'activité réelle de l'entreprise de transport.
# Principe en 2 temps :
#   1. new_order()  crée une commande ENTIÈRE avec toute sa "vérité" : client, produit, trajets,
#                   prix, date de livraison, date de facturation... Rien n'est encore écrit.
#   2. render()     "photographie" la commande à une date d'extraction donnée : seuls les
#                   événements déjà passés à cette date sont visibles. Ex. fin janvier la
#                   commande est livrée mais pas facturée ; fin février elle est facturée.
#                   La même commande réapparaît donc d'un mois à l'autre avec la MÊME clé et
#                   des valeurs mises à jour : c'est le cas réel du MERGE (upsert).
# Le fichier produit aussi : les factures clients (TAXE / TAXD), les problèmes de voyage
# (VOYA_PB) et les commandes annulées (OTSU).
# ============================================================================

"""Tables de faits : commandes (OT) et tout ce qui en découle.

Chaque commande est d'abord simulée en entier ("vérité" : création, réalisation,
facturation client). Elle est ensuite "rendue" à une date
d'extraction donnée : seuls les événements passés à cette date sont visibles.
Une commande qui évolue après le mois de sa création est donc ré-extraite le mois
de son évolution (même clé, valeurs mises à jour) -> cas réel de MERGE.
"""
from datetime import date, timedelta

# Dernier jour d'un mois (les factures sont émises en fin de mois).
from .config import month_end
# On réutilise les activités, leurs poids et les agences définis dans dims.py.
from .dims import ACTIVITES, ACTI_WEIGHTS, AGENCES

# Unité de mesure de chaque activité : { "BPE": "M3", "GRA": "T", ... }.
UNIT_BY_ACTIVITY = {a[0]: a[4] for a in ACTIVITES}
# Fourchette de quantité par chargement selon l'unité : 18 à 29,5 tonnes, 5 à 9 m3, 14 à 26 palettes, 3 à 10 heures.
QUANTITY_RANGE_BY_UNIT = {"T": (18, 29.5), "M3": (5, 9), "PA": (14, 26), "H": (3, 10)}
UNIT_CODE = {"T": "TO", "M3": "M3", "PA": "PA", "H": "HE"}   # code unité OMP (2 car.)


# Fabrique de numéros uniques : un compteur par type d'identifiant (commande, voyage, facture...).
class IdSequence:
    # Constructeur.
    def __init__(self):
        # Valeur de départ de chaque compteur. Chaque famille démarre dans une tranche différente (commandes à 4 millions, voyages à 3 millions...) pour que les numéros se distinguent.
        self.counters = {"ORTR": 4_000_000, "OT": 7_000_000, "OTTP": 2_000_000, "VOYA": 3_000_000, "SEQC": 5_000_000,
                         # Lignes de facture client, factures, problèmes de voyage.
                         "TAXD": 9_000_000, "TAXE": 600_000, "FAC": 2_300_000, "VOYA_PB": 1}

    # Permet d'écrire self.seq("ORTR") pour obtenir le numéro suivant du compteur "ORTR".
    def __call__(self, counter_name):
        self.counters[counter_name] += 1
        return self.counters[counter_name]


# Tire une heure décimale aléatoire (par pas d'un quart d'heure) : 5,25, 8,5, 17,75
def _random_hour(random_generator):
    return round(random_generator.randint(5, 17) + random_generator.choice([0, .25, .5, .75]), 2)


# L'objet qui crée les commandes et les factures. Un seul exemplaire, créé par generate.py.
class Facts:
    # Constructeur : configuration, référentiels, remplisseur de colonnes, hasard, indice gazole.
    def __init__(self, config, dims, filler, random_generator, gazole):
        self.config, self.dims, self.filler, self.random_generator, self.gazole = config, dims, filler, random_generator, gazole
        self.id_generator = IdSequence()
        self.queue = {}          # (année, mois) -> [commandes] à ré-extraire
        self.open_customer_invoices = {}            # (client facturé, année, mois) -> facture client en cours
        self.loading_sites = {}        # agence -> sites de chargement
        for agency_code, city_name, postal_code in AGENCES:
            # On crée 2 à 4 sites de chargement (cimenterie, carrière, centrale à béton, dépôt) situés dans sa ville.
            self.loading_sites[agency_code] = [(f"P{agency_code}{site_index}", f"{site_type} {city_name}", postal_code) for site_index, site_type in
                                               enumerate(["CIMENTERIE", "CARRIERE", "CENTRALE", "DEPOT"][:random_generator.randint(2, 4)])]
        # Liste des activités réellement utilisées (poids non nul)
        self.activity_codes = [activity_code for activity_code, weight in ACTI_WEIGHTS.items() if weight]
        # Et leurs poids, pour tirer l'activité d'une commande selon sa fréquence.
        self.activity_weights = [ACTI_WEIGHTS[agency_code] for agency_code in self.activity_codes]

    # ================================================================ simulation
    # CRÉE UNE COMMANDE complète passée le jour order_date. cancelled=True si elle sera annulée. Renvoie un dictionnaire "order" contenant toute sa vérité.
    def new_order(self, order_date, cancelled=False):
        random_generator, dims, pools = self.random_generator, self.dims, self.dims.pools
        clients = dims.rows["CLTS"]
        # choix client pondéré (gros clients plus fréquents)
        # Si la liste des clients a changé depuis le dernier appel (nouveaux clients)
        if not hasattr(self, "_client_weights") or self._client_count != len(pools["CLTS"]):
            self._client_codes = pools["CLTS"]
            # Et leur poids commercial (les gros clients commandent plus souvent)
            self._client_weights = [clients[(client_code,)]["_W"] for client_code in self._client_codes]
            self._client_count = len(self._client_codes)
        client_code = random_generator.choices(self._client_codes, self._client_weights)[0]
        client = clients[(client_code,)]
        # Tirage de l'activité (ciment, béton, granulats...), pondéré par la fréquence de chaque activité.
        activity = random_generator.choices(self.activity_codes, self.activity_weights)[0]
        unit = UNIT_BY_ACTIVITY[activity]
        # Agence : celle du client dans 85 % des cas, une autre sinon.
        agency = client["_AGCE"] if random_generator.random() < .85 else random_generator.choice(pools["AGCE"])
        # 1,2 % des commandes sont rattachées à l'agence "07"
        if random_generator.random() < .012:
            agency = "07"                                       # agence technique (à exclure)
        # Type de commande : C normale (93 %), A avoir (2,5 %), H hors facturation (3 %), G gratuit (1,5 %).
        order_type = random_generator.choices(["C", "A", "H", "G"], [93, 2.5, 3, 1.5])[0]
        entry_hour = _random_hour(random_generator)
        # Date de chargement prévue : le jour même, ou 1 à 10 jours plus tard (plutôt 1 ou 2 jours).
        planned_loading_date = order_date + timedelta(days=random_generator.choices([0, 1, 2, 3, 5, 7, 10], [10, 35, 22, 12, 9, 7, 5])[0])
        # 6 % des commandes ont 2 phases (deux voyages) ; les autres une seule.
        phase_count = 2 if random_generator.random() < .06 else 1
        # Le dictionnaire de la commande : numéros (ORTR, OT), date et heure de saisie, client, activité, produit, agence, type
        order = {"ORTR": self.id_generator("ORTR"), "OT": self.id_generator("OT"), "DTDOSI": order_date, "HDOSI": entry_hour, "CLT": client_code, "c": client,
                 "ACTI": activity, "UNIT": unit, "EAN": random_generator.choice(dims.prod_by_acti[activity]), "AGCE": agency, "TYPC": order_type,
                 # Prestation : transport complet le plus souvent ; la prestation "BAS" (bas carbone) n'existe qu'à partir de juin 2025.
                 "PRST": random_generator.choices(["TL", "TP", "NAV", "MAN", "ATT", "POMP", "URG"] + (["BAS"] if order_date >= date(2025, 6, 1) else []),
                                                  [55, 12, 10, 5, 4, 3, 4] + ([7] if order_date >= date(2025, 6, 1) else []))[0],
                 # Dates, drapeau d'annulation et liste (vide pour l'instant) des phases.
                 "DTCE1": planned_loading_date, "cancelled": cancelled, "phases": []}
        # 3 % des commandes sont internationales ("I"), les autres nationales ("N").
        order["INTER"] = "I" if random_generator.random() < .03 else "N"
        # réalisation
        # Retard éventuel de réalisation : 0 jour (60 %), 1 jour ou 2 jours.
        delay_days = random_generator.choices([0, 0, 0, 1, 2], [60, 15, 10, 10, 5])[0]
        # Une commande est réalisée si elle n'est pas annulée, sauf 1,5 % qui ne sont jamais réalisées.
        is_realised = not cancelled and random_generator.random() > .015
        # Date de chargement réelle : prévue + retard, ou vide si non réalisée.
        order["DTR1"] = planned_loading_date + timedelta(days=delay_days) if is_realised else None
        # Si la date réelle dépasse la fin de la simulation de plus de 60 jours
        if order["DTR1"] and order["DTR1"] > self.config.end + timedelta(days=60):
            # On la supprime (la commande ne sera jamais réalisée dans notre fenêtre).
            order["DTR1"] = None
        site = random_generator.choice(self.loading_sites[agency])
        load_city = dims.cities_by_cp.get(site[2]) or dims._city()
        # Total du prix de la commande, cumulé phase par phase (non utilisé ensuite).
        total_price = 0.0
        for phase_index in range(phase_count):
            # 30 % des voyages sont confiés à un transporteur sous-traitant (affrété).
            is_subcontracted = random_generator.random() < .3
            subcontractor = None
            if is_subcontracted:
                subcontractor = random_generator.choice(pools["AFFRETE"])
            # Sinon, 1 % des voyages sont rattachés au fournisseur "TLS"
            elif random_generator.random() < .01:
                subcontractor = "TLS"                                   # fournisseur par défaut (à exclure)
            if order["INTER"] == "I":
                destination = random_generator.choice([city for city in dims.cities if city["PAYS"] != 250])
                # Distance de 220 à 620 km.
                distance_km = random_generator.uniform(220, 620)
            else:
                # Destination : une commune au hasard (25 %) ou celle du client (75 %)
                destination = dims._city() if random_generator.random() < .25 else dims.cities_by_cp.get(client["CP"]) or dims._city()
                # Distance : 62 % courtes (8-60 km), 31 % moyennes (60-180 km), 7 % longues (180-450 km).
                distance_km = random_generator.choices([random_generator.uniform(8, 60), random_generator.uniform(60, 180), random_generator.uniform(180, 450)], [62, 31, 7])[0]
            min_quantity, max_quantity = QUANTITY_RANGE_BY_UNIT[unit]
            # Quantité : valeur à virgule pour tonnes et m3, entier pour palettes et heures.
            quantity = round(random_generator.uniform(min_quantity, max_quantity), 2) if unit in ("T", "M3") else float(random_generator.randint(int(min_quantity), int(max_quantity)))
            # Prix du voyage : 70 € de base + (km aller-retour x tarif de 1,9 à 2,6 € / km).
            price = round(70 + distance_km * 2 * random_generator.uniform(1.9, 2.6), 2)
            if activity == "LOC":
                # Prix = nombre d'heures x taux horaire de 62 à 78 €.
                price = round(quantity * random_generator.uniform(62, 78), 2)
            if order_type == "G":
                price = 0.0
            # Numéros uniques de l'ordre de transport (OTTP) et du voyage (VOYA).
            ottp_id, voya_id = self.id_generator("OTTP"), self.id_generator("VOYA")
            # Deux séquences : le point de chargement et le point de livraison, chacune avec un numéro.
            sequence_ids = [self.id_generator("SEQC"), self.id_generator("SEQC")]
            # 7 % des voyages livrent plusieurs points
            if random_generator.random() < .07:
                sequence_ids.append(self.id_generator("SEQC"))               # livraison multi-points
            # Durée du trajet : le jour même sous 250 km, sinon 1 jour.
            transit_days = 0 if distance_km < 250 else 1
            # Date de livraison réelle = date de chargement + durée (vide si non réalisée).
            delivery_date = order["DTR1"] + timedelta(days=transit_days) if order["DTR1"] else None
            if delivery_date and phase_index == 1:
                delivery_date += timedelta(days=1)
            # Montant payé au transporteur : 74 à 90 % du prix de vente si le voyage est sous-traité ; 0 sinon.
            subcontractor_cost = round(price * random_generator.uniform(.74, .9), 2) if subcontractor and subcontractor != "TLS" else 0.0
            # Le dictionnaire de la phase : numéros, quantité, prix, distance, site, destination, dates
            phase = {"OTTP": ottp_id, "VOYA": voya_id, "SEQC": sequence_ids, "aff": subcontractor, "km": round(distance_km, 1), "qty": quantity, "price": price,
                     # Montant sous-traitant, destination, site de chargement, date de livraison.
                     "mttraf": subcontractor_cost, "dest": destination, "load": site, "load_city": load_city, "dtr_liv": delivery_date,
                     # Si le voyage n'est pas sous-traité : on lui attribue un tracteur et une remorque tirés au hasard.
                     "TRAC": None if subcontractor else random_generator.choice(pools["TRAC"]), "REMQ": None if subcontractor else random_generator.choice(pools["REMQ"]),
                     # Et un conducteur ; perte de quantité à la livraison (0 à 3 %).
                     "COND1": None if subcontractor else random_generator.choice(pools["COND"]), "hload": _random_hour(random_generator), "qloss": random_generator.uniform(.97, 1.0)}
            total_price += price
            order["phases"].append(phase)
        if order_type == "A":                                       # avoir : montant négatif partiel
            for phase in order["phases"]:
                # Le prix devient NÉGATIF et représente 5 à 30 % du prix initial.
                phase["price"] = -round(phase["price"] * random_generator.uniform(.05, .3), 2)
        # Date de livraison de la commande : celle de la dernière phase.
        order["DTCD1"] = order["phases"][-1]["dtr_liv"] or planned_loading_date
        # facturation client : fin du mois de la livraison (sauf hors facturation / gratuit / annulé)
        # Date de dernière livraison réelle parmi les phases.
        last_delivery_date = max((phase["dtr_liv"] for phase in order["phases"] if phase["dtr_liv"]), default=None)
        order["last_liv"] = last_delivery_date
        # Date de facturation client : fin du mois de la livraison. Pas de facture pour les commandes hors facturation (H), gratuites (G) ou non livrées.
        order["DTFAC"] = month_end(last_delivery_date.year, last_delivery_date.month) if last_delivery_date and order_type not in ("H", "G") else None
        # 4 % des factures sont tardives
        if order["DTFAC"] and random_generator.random() < .04:                # facturation tardive
            next_date = order["DTFAC"] + timedelta(days=5)
            order["DTFAC"] = month_end(next_date.year, next_date.month)
        if cancelled:
            # Date de suppression : 0 à 4 jours après la saisie
            order["DTSUP"] = order_date + timedelta(days=random_generator.randint(0, 4))
            # Et motif d'annulation tiré au hasard.
            order["ID_MTFA"] = random_generator.choice(pools["MTFA"])
        # événements à venir et dates d'extraction
        # Liste des dates où la commande change (saisie, livraison, facture, suppression). Sert à savoir dans QUELS MOIS la ré-extraire.
        order["events"] = sorted({event_date for event_date in [order_date, last_delivery_date, order["DTFAC"], order.get("DTSUP")] if event_date})
        order["fixed"] = {}    # valeurs tirées une fois pour toutes (stabilité entre ré-extractions)
        # La commande est prête : toute sa vérité est dans ce dictionnaire.
        return order

    # Liste des mois où la commande doit apparaître dans les fichiers (un mois par événement, dans la limite de la date de fin).
    def extraction_months(self, order):
        return sorted({(event_date.year, event_date.month) for event_date in order["events"] if event_date <= self.config.end})

    # ================================================================ rendu à une date d'extraction
    # "PHOTOGRAPHIE" d'une commande telle qu'elle est visible à la date cutoff (fin du mois d'extraction). Renvoie les lignes ORTR, OTTP, VOYA, SEQC.
    def render(self, order, cutoff):
        """Renvoie {table: [rows]} pour la commande telle que vue au `cutoff`."""
        random_generator, filler = self.random_generator, self.filler
        out = {"ORTR": [], "OTTP": [], "VOYA": [], "SEQC": []}
        # Petit outil : "cet événement est-il déjà passé à la date d'extraction ?".
        is_visible = lambda event_date: event_date is not None and event_date <= cutoff
        client = order["c"]
        if order["cancelled"] and is_visible(order["DTSUP"]):
            return out                                        # supprimée d'ORTR -> part dans OTSU
        is_realised = is_visible(order["last_liv"])
        is_invoiced = is_visible(order["DTFAC"])
        # État de facturation : F = facturée, P = à facturer (livrée mais pas encore facturée), vide sinon. C'est ce champ qui change d'un mois à l'autre pour une même commande.
        billing_state = "F" if is_invoiced else ("P" if is_realised and order["TYPC"] not in ("H", "G") else None)
        net_amount = round(sum(phase["price"] for phase in order["phases"]), 2)
        # La première phase (la plus utilisée dans les champs de la commande).
        first_phase = order["phases"][0]
        stable_values = order["fixed"]
        # LA LIGNE ORTR (table des commandes) : identifiants, date et heure de saisie, type, agence, produit, libellé, client
        ortr_row = {"ORTR": order["ORTR"], "OT": order["OT"], "DTDOSI": order["DTDOSI"], "HDOSI": order["HDOSI"], "TYPC_NCD": order["TYPC"],
                    "AGCE": order["AGCE"], "EAN": order["EAN"], "LIB": self.dims.rows["PROD"][(order["EAN"],)]["DESIGN"], "CLT": order["CLT"],
                    "ACTI": order["ACTI"], "PRST": order["PRST"], "ETATF": billing_state, "TITR": stable_values.setdefault("TITR", random_generator.choice(["T01", "T01", "T02", "T03"])),
                    "TIPF": f"PF{order['AGCE']}", "DTFAC": order["DTFAC"] if is_invoiced else None, "TAXA": "GR" if order["TYPC"] == "G" else None,
                    # États : transmise (T) si facturée, réalisée (V) si livrée ; montant net.
                    "ETATT": "T" if is_invoiced else None, "ETATR": "V" if is_realised else None, "MTNET": net_amount,
                    # Mode de réception de la commande (téléphone, mail, EDI, portail), contrat : tirés UNE fois (setdefault) puis réutilisés.
                    "TYPC_MRD": stable_values.setdefault("MRD", random_generator.choices(["TE", "ML", "ED", "PO"], [30, 40, 20, 10])[0]),
                    "CONTRAT": stable_values.setdefault("CONTRAT", random_generator.choice(["CT0001", "CT0002", "CT0003", "CT0010", "CT0042"])),
                    # Aller (A) ou aller-retour (T), international ou pas
                    "ALRE": "T" if len(order["phases"]) > 1 else "A", "INTER": order["INTER"], "EXPRT": "E" if order["INTER"] == "I" else None,
                    # Commercial du client, référence du dossier et du bon de commande (stables)
                    "ACOM": client["ACOM"], "APAF": None, "REFDOS": stable_values.setdefault("REFDOS", f"DOS{random_generator.randint(100000, 999999)}"),
                    # Numéro de commande client et référence libre (stables)
                    "CDECLT": stable_values.setdefault("CDECLT", f"BC-{random_generator.randint(1000000, 9999999)}"),
                    "REFCDE": stable_values.setdefault("REFCDE", random_generator.choice([None, None, "CHANTIER A", "LOT 2", "URGENT", "PHASE 3"])),
                    # Dates de chargement et de livraison prévues, référence de réception, exploitant (tirés une fois)
                    "DTCE1": order["DTCE1"], "DTCD1": order["DTCD1"], "RECEP": stable_values.setdefault("RECEP", f"Q{random_generator.randint(1000000, 9999999)}" if order["ACTI"] in ("CIM", "BPE", "CEN", "CHX") else None),
                    "PORD": stable_values.setdefault("PORD", random_generator.choice(self.dims.pools["SEDENT"])), "NBPT2": sum(len(phase["SEQC"]) for phase in order["phases"]),
                    "NBCHG2": len(order["phases"]), "NBLIV2": sum(len(phase["SEQC"]) - 1 for phase in order["phases"]),
                    # Séquences de départ et d'arrivée, numéro de CMR (lettre de voiture)
                    "SEQCE": first_phase["SEQC"][0], "SEQCD": order["phases"][-1]["SEQC"][-1], "CMR": f"CMR{order['OT']}",
                    # Numéros de facture et de TAXE (visibles seulement si facturée), date de transfert
                    "FAC": order.get("FAC") if is_invoiced else None, "TAXE": order.get("TAXE") if is_invoiced else None,
                    "DTTF": order["last_liv"] if is_realised else None, "KMSTA": round(sum(phase["km"] for phase in order["phases"]), 1),
                    # Société, villes de départ et d'arrivée, libellé de la quantité
                    "SOCF": "61", "VE": first_phase["load_city"]["VILLE"], "VD": first_phase["dest"]["VILLE"], "LIBQTE": f"{first_phase['qty']} {order['UNIT']}",
                    "MMEXN": None, "AGENU": stable_values.get("PORD"), "SCONTRAT": None, "SCONTRAT2": None, "CONTRAT2": None,
                    "AFFAIRE_ID": None, "ID_CONTRAT_LIGNE": None, "TARIF": f"TF{order['ACTI']}", "DTDOS": order["DTDOSI"]}
        # On ajoute la ligne ORTR (après avoir complété ses colonnes restantes avec des valeurs stables).
        out["ORTR"].append(self._fill_fixed("ORTR", ortr_row, order, order["DTDOSI"]))
        # Pour chaque phase, on fabrique ses lignes OTTP (ordre de transport), VOYA (voyage) et SEQC (séquences).
        for phase_index, phase in enumerate(order["phases"]):
            # La phase est-elle livrée à cette date ? (is_phase_delivered)
            is_phase_delivered = is_visible(phase["dtr_liv"])
            destination, loading_city = phase["dest"], phase["load_city"]
            # Statut de la phase : LIVRE si livrée, ENCOURS si le chargement a eu lieu, PLANIF si c'est pour demain, CREE sinon.
            phase_status = ("LIVRE" if is_phase_delivered else ("ENCOURS" if is_visible(order["DTR1"]) else ("PLANIF" if is_visible(order["DTCE1"] - timedelta(days=1)) else "CREE")))
            if is_phase_delivered and is_invoiced:
                phase_status = "CLOT"
            # LA LIGNE OTTP : numéros, séquences de départ et d'arrivée
            ottp_row = {"OTTP": phase["OTTP"], "ORTR": order["ORTR"], "OT": order["OT"], "VOYA": phase["VOYA"], "SEQCE": phase["SEQC"][0], "SEQCD": phase["SEQC"][-1],
                        "TRAC": phase["TRAC"], "REMQ": phase["REMQ"], "COND1": phase["COND1"], "COND2": None, "AFFRETE": phase["aff"], "AGCE": order["AGCE"],
                        # Dates réelles (visibles seulement une fois passées), codes postaux et villes de départ et d'arrivée
                        "DTR1": order["DTR1"] if is_visible(order["DTR1"]) else None, "DTR2": phase["dtr_liv"] if is_phase_delivered else None, "CPE": loading_city["CP"], "VE": loading_city["VILLE"],
                        "CPD": destination["CP"], "VD": destination["VILLE"], "CLT": order["CLT"], "MTNET": phase["price"], "MTTRAF": phase["mttraf"],
                        # Kilomètres, rang de la phase, facture transporteur (toujours vide : hors périmètre)
                        "MTACTR": phase["mttraf"], "KMS": int(phase["km"]), "LG": phase_index + 1, "TAFE": None,
                        # Statut (identifiant de la liste de valeurs), état de validation
                        "LSTV_STATUT_OTTP": self.dims.lstv_ids[("DASH", phase_status)], "ETATV": "V" if is_phase_delivered else "N",
                        # Émissions de CO2 prévues (0,82 kg par km) et réelles (+/- 10 %)
                        "CO2_PREV": int(phase["km"] * 2 * .82), "CO2_REEL": int(phase["km"] * 2 * .82 * random_generator.uniform(.9, 1.1)) if is_phase_delivered else None,
                        "MMEX": None, "TIPF": f"PF{order['AGCE']}", "MTTR": None, "OTTPR": None}
            # On ajoute la ligne OTTP (colonnes restantes complétées avec des valeurs stables).
            out["OTTP"].append(self._fill_fixed("OTTP", ottp_row, order, order["DTDOSI"], f"OTTP{phase_index}"))
            # LA LIGNE VOYA : le voyage (numéros, activité, type normal, affrété)
            voya_row = {"VOYA": phase["VOYA"], "ORTR": order["ORTR"], "OT": order["OT"], "ACTI": order["ACTI"], "TYPC_VOY": "N", "AFFRETE": phase["aff"],
                        "TRAC": phase["TRAC"], "REMQ": phase["REMQ"], "COND1": phase["COND1"], "COND2": None,
                        "DT1": phase["dtr_liv"] if is_phase_delivered else None, "DT2": phase["dtr_liv"] if is_phase_delivered else None,
                        "H1": phase["hload"] if is_phase_delivered else None, "H2": round(min(phase["hload"] + 1.5, 23.5), 2) if is_phase_delivered else None,
                        "CP1": loading_city["CP"], "CP2": destination["CP"], "V1": loading_city["VILLE"], "V2": destination["VILLE"],
                        "CLECOM1": loading_city["CLECOM"], "CLECOM2": destination["CLECOM"], "ETAT": "R" if is_phase_delivered else "N",
                        # Séquences de départ et d'arrivée, état de facturation
                        "SEQC1": phase["SEQC"][0], "SEQC2": phase["SEQC"][-1], "ETATF": billing_state, "TAFE": None,
                        "MTTRAF": phase["mttraf"], "MTACTR": phase["mttraf"], "MTNET": phase["price"],
                        "COUTP": round(phase["km"] * 2 * 1.65, 2) if not phase["aff"] else 0.0, "KMS": int(phase["km"] * 2), "KMST": int(phase["km"] * 2),
                        # Prestation, agence, national ou international
                        "PRST": order["PRST"], "AGCE": order["AGCE"], "NATIONAL": "N" if order["INTER"] == "I" else "O", "MMEX": None, "MMEXN": None,
                        "VTET": None, "TPS": round(phase["km"] * 2 / 55 + 1.2, 2), "TITREPF": ortr_row["TITR"]}
            out["VOYA"].append(self._fill_fixed("VOYA", voya_row, order, order["DTDOSI"], f"VOYA{phase_index}"))
            # Pour chaque séquence de la phase (j = 0 : chargement ; les autres : livraisons)
            for sequence_index, sequence_id in enumerate(phase["SEQC"]):
                is_loading_point = sequence_index == 0
                location = loading_city if is_loading_point else destination
                planned_date = order["DTCE1"] if is_loading_point else (order["DTCE1"] + (phase["dtr_liv"] - order["DTR1"] if phase["dtr_liv"] else timedelta(0)))
                actual_date = (order["DTR1"] if is_loading_point else phase["dtr_liv"])
                is_reached = is_visible(actual_date)
                planned_hour = phase["hload"] if is_loading_point else round(min(phase["hload"] + 2, 21), 2)
                # Quantité de la séquence (divisée par deux s'il y a plusieurs points de livraison).
                quantity = phase["qty"] if sequence_index < 2 or not phase["SEQC"][2:] else round(phase["qty"] / 2, 2)
                # LA LIGNE SEQC : une séquence (un arrêt) : identifiants, point de livraison ou de chargement
                seqc_row = {"SEQC": sequence_id, "OT": order["OT"], "OTTP": phase["OTTP"], "VOYA": phase["VOYA"],
                            "PTLG": phase["load"][0] if is_loading_point else f"{order['CLT']}K{sequence_index}", "CLTPT": None if is_loading_point else order["CLT"],
                            "CP": location["CP"], "VILLE": location["VILLE"], "CLECOM": location["CLECOM"], "PAYS": location["PAYS"],
                            "ACTV": order["ACTI"][:3], "ENS1": phase["load"][1] if is_loading_point else f"CHANTIER {order['c']['ENS1']}"[:40],
                            "ADR1": f"{(sequence_id % 200) + 1} {'ZI' if is_loading_point else 'RUE DU CHANTIER'}", "DTC1": planned_date, "HC1": planned_hour,
                            "DTC2": planned_date, "HC2": round(min(planned_hour + 2, 22), 2),
                            # Dates et heures réelles d'arrivée, visibles seulement une fois passées
                            "DTR1": actual_date if is_reached else None, "HR1": round(planned_hour + (sequence_id % 7) / 4 - .5, 2) if is_reached else None,
                            "DTR2": actual_date if is_reached else None, "HR2": round(planned_hour + 1 + (sequence_id % 5) / 4, 2) if is_reached else None,
                            # Type de chargement, quantité prévue et quantité réellement livrée
                            "TYPC_NCH": "Q" if ortr_row["RECEP"] else None, "LIBQTE": f"{quantity} {order['UNIT']}",
                            # (Quantité réelle livrée : visible seulement une fois l'arrêt passé.)
                            "LIBQTER": f"{round(quantity * phase['qloss'], 2)} {order['UNIT']}" if is_reached else None, "EAN": order["EAN"],
                            "ETATC": "C" if is_reached else None, "ALRE": "A", "ETATV": "V" if is_reached else "N",
                            "FM0_BEN": None, "FM0_BEN2": None, "ZONE_ID": None}
                out["SEQC"].append(self._fill_fixed("SEQC", seqc_row, order, order["DTDOSI"], f"SEQC{sequence_id}"))
        return out

    # Complète les colonnes secondaires UNE SEULE FOIS par objet, pour qu'elles restent identiques d'une extraction à l'autre. Sans cela, une commande semblerait modifiée à chaque mois.
    def _fill_fixed(self, table, row, order, reference_date, stable_key_tag=None):
        """Remplit les colonnes génériques une seule fois par objet -> stables entre deux extractions."""
        # Clé de stockage : la table, ou un tag précis (ex. "VOYA0", "SEQC5100000").
        key = stable_key_tag or table
        generated_columns = order["fixed"].get("_g_" + key)
        if generated_columns is None:
            generated_columns = {}
            row_copy = dict(row)
            # On complète la copie avec des valeurs générées (values.py)
            self.filler.fill(table, row_copy, self.random_generator, reference_date)
            # Et on ne garde que les colonnes AJOUTÉES (celles qui n'étaient pas dans la ligne d'origine)
            generated_columns = {column_name: value for column_name, value in row_copy.items() if column_name not in row}
            order["fixed"]["_g_" + key] = generated_columns
        row.update(generated_columns)
        return row

    # ================================================================ facturation
    # Fabrique les LIGNES d'une facture client (TAXD) pour une commande : transport, attente, surcharge gazole, remise
    def invoice_lines(self, order):
        """Lignes de taxation client (TAXD) d'une commande facturée."""
        random_generator = self.random_generator
        net_amount = round(sum(phase["price"] for phase in order["phases"]), 2)
        quantity = sum(phase["qty"] for phase in order["phases"])
        # Ligne 1 : le transport (FRNT = type de frais "TRP"), prix unitaire = montant / quantité.
        lines = [dict(FRNT="TRP", LIB=f"TRANSPORT {order['ACTI']}", QTE=quantity, UNITE=UNIT_CODE[order["UNIT"]],
                      PU=round(net_amount / quantity, 4) if quantity else 0, MTHT=net_amount, FM0_FRT="TR", FM1_FRT="LT", NATLG="F")]
        if order["TYPC"] == "A":
            return lines
        # 30 % des commandes ont une ligne de temps d'attente facturé
        if random_generator.random() < .3:
            # Tarif horaire de 38 à 62 € et nombre d'heures de 0,5 à 3
            unit_price, hours = round(random_generator.uniform(38, 62), 2), random_generator.choice([.5, 1, 1.5, 2, 3])
            lines.append(dict(FRNT="ATT", LIB="TEMPS D'ATTENTE", QTE=hours, UNITE="HE", PU=unit_price, MTHT=round(unit_price * hours, 2),
                              FM0_FRT="TR", FM1_FRT="MA", NATLG="F"))
        # Indice gazole du mois de la facture (150 par défaut = pas de surcharge).
        fuel_index = self.gazole.get((order["DTFAC"].year, order["DTFAC"].month), 150)
        # Taux de surcharge : 30 % de l'écart de l'indice à 150 (jamais négatif).
        surcharge_rate = max(0.0, (fuel_index / 150 - 1) * .3)
        # Si le gazole est cher, 85 % des factures reçoivent la surcharge
        if surcharge_rate > 0 and random_generator.random() < .85:
            # Montant de la surcharge
            line_amount = round(net_amount * surcharge_rate, 2)
            # Ligne "INDEXATION GAZOLE x %" (l'API gazole et la base se recoupent ainsi).
            lines.append(dict(FRNT="GAZ", LIB=f"INDEXATION GAZOLE {surcharge_rate * 100:.2f}%", QTE=1, UNITE="FO", PU=line_amount, MTHT=line_amount,
                              FM0_FRT="TX", FM1_FRT="GZ", NATLG="F"))
        # 8 % des factures ont une remise commerciale
        if random_generator.random() < .08:
            # De 3 % (montant négatif)
            line_amount = -round(net_amount * .03, 2)
            # Ligne "REMISE COMMERCIALE 3%".
            lines.append(dict(FRNT="REM", LIB="REMISE COMMERCIALE 3%", QTE=1, UNITE="FO", PU=line_amount, MTHT=line_amount, FM0_FRT="RM",
                              FM1_FRT="CO", NATLG="R", TXREM=3.0, MTBASEREM=net_amount))
        # 5 % des factures ont une ligne de texte libre
        if random_generator.random() < .05:
            # Ligne "TEXTE" sans montant (règle métier : le pipeline doit la filtrer).
            lines.append(dict(FRNT="TEXTE", LIB="LIVRAISON SELON BON CLIENT", QTE=0, UNITE=None, PU=0, MTHT=0,
                              FM0_FRT=None, FM1_FRT=None, NATLG="M"))
        return lines

    # Rattache la commande à la facture client du mois et crée ses lignes TAXD. Appelée par generate.py le mois de facturation.
    def bill(self, order):
        """Rattache la commande à la facture client du mois (TAXE) et crée ses TAXD."""
        client = order["c"]
        # Clé de la facture : (client facturé, année, mois). Plusieurs commandes d'un même client le même mois vont sur UNE facture.
        key = (client["FAC_CLT"], order["DTFAC"].year, order["DTFAC"].month)
        invoice = self.open_customer_invoices.get(key)
        if invoice is None:
            # On la crée avec de nouveaux numéros (TAXE = n° d'en-tête, FAC = n° de facture), le client, les conditions de règlement et une liste de lignes vide.
            invoice = self.open_customer_invoices[key] = {"TAXE": self.id_generator("TAXE"), "FAC": self.id_generator("FAC"), "CLT": client["CLT"], "FAC_CLT": client["FAC_CLT"],
                                                          "RGT_CLT": client["RGT_CLT"], "DTFCT": order["DTFAC"], "ACTI": order["ACTI"], "lines": [],
                                                          "MODRGT": client["MODRGT"], "DELRGT": client["DELRGT"], "nb": 0, "intl": True}
        # On mémorise les numéros de facture dans la commande (visibles ensuite dans ORTR).
        order["TAXE"], order["FAC"] = invoice["TAXE"], invoice["FAC"]
        invoice["nb"] += 1
        # La facture n'est "internationale" (TVA à 0) que si TOUTES ses commandes le sont.
        invoice["intl"] &= order["INTER"] == "I"
        # Pour chaque ligne de facture de la commande (numérotée à partir de 1)
        for line_number, line in enumerate(self.invoice_lines(order), 1):
            # On complète avec : commande, facture, numéro de ligne, taux de TVA (9 = exonéré à l'international, 1 = 20 %), devise
            line.update({"ORTR": order["ORTR"], "TAXE": invoice["TAXE"], "TAXD": self.id_generator("TAXD"), "OT": order["OT"], "LG": line_number, "FAC": invoice["FAC"],
                         "CDTVA": 9 if order["INTER"] == "I" else 1, "DEVISE": "EUR", "REEL": "O", "TARIF": f"TF{order['ACTI']}",
                         "SUSTAX": "N", "ENCAIS": "N", "DTACTS": order["last_liv"], "AFAC": "O", "EDITE": "O", "GERE": "O", "ASML": "N"})
            line.setdefault("TXREM", 0.0)
            line.setdefault("MTBASEREM", 0.0)
            invoice["lines"].append(line)

    # CLÔTURE les factures clients du mois : renvoie les en-têtes (TAXE) et les lignes (TAXD).
    def close_invoices(self, year, month):
        """Factures client du mois -> lignes TAXE + TAXD."""
        invoice_headers, invoice_line_rows = [], []
        for key in [invoice_key for invoice_key in self.open_customer_invoices if (invoice_key[1], invoice_key[2]) == (year, month)]:
            invoice = self.open_customer_invoices.pop(key)
            net_total = round(sum(line["MTHT"] for line in invoice["lines"]), 2)
            # TVA : 0 si internationale, sinon 20 %
            vat_amount = 0.0 if invoice["intl"] else round(net_total * .2, 2)
            # Et l'en-tête de facture : numéros, client, conditions de règlement
            row = {"TAXE": invoice["TAXE"], "CLT": invoice["CLT"], "FAC": invoice["FAC"], "MODRGT": invoice["MODRGT"], "DELRGT": invoice["DELRGT"],
                   "DTFCT": invoice["DTFCT"], "DTPRF": invoice["DTFCT"], "SOCF": "61", "ETAT": "E", "TXCD": 9 if invoice["intl"] else 1,
                   "MTNET": net_total, "ETATV": "V", "ETATM": "N", "MTTTC": round(net_total + vat_amount, 2), "NBROT": invoice["nb"], "DVFCT": "EUR",
                   "DVSCT": "EUR", "MTEXO": net_total if invoice["intl"] else 0.0, "MTTVA": vat_amount, "FAC_CLT": invoice["FAC_CLT"],
                   # Client payeur, date de transfert (1 à 6 jours après)
                   "RGT_CLT": invoice["RGT_CLT"], "VFTRF": "V", "DTTRF": invoice["DTFCT"] + timedelta(days=self.random_generator.randint(1, 6)),
                   # Activité, encaissement, client sous mandat
                   "ACTI": invoice["ACTI"], "ENCAIS": "N", "ISMANDATE": 0,
                   "COMMENTAIRE": None, "FE_TYPE_FACTURE": "380" if net_total >= 0 else "381", "AVOIR": None,
                   # Type de document (380 facture, 381 avoir), identifiant et statut technique (SENT à partir de septembre 2026).
                   "INVOICE_ID": f"INV-{invoice['FAC']}", "TECHNICAL_STATUS": "SENT" if invoice["DTFCT"] >= date(2026, 9, 1) else None}
            invoice_headers.append(self.filler.fill("TAXE", row, self.random_generator, invoice["DTFCT"]))
            for line in invoice["lines"]:
                invoice_line_rows.append(self.filler.fill("TAXD", line, self.random_generator, invoice["DTFCT"]))
        return invoice_headers, invoice_line_rows

    # ================================================================ faits secondaires
    # Problèmes de voyage (VOYA_PB) d'une commande réalisée. Chacun peut avoir deux versions (ouverture puis mise à jour).
    def side_facts(self, order):
        """Événements secondaires d'une commande réalisée : problèmes de voyage."""
        random_generator, dims = self.random_generator, self.dims
        # Seul événement secondaire conservé : les problèmes de voyage, servis ensuite par l'API.
        facts = {"VOYA_PB": []}
        if not order["last_liv"]:
            return facts
        for phase in order["phases"]:
            if not phase["dtr_liv"]:
                continue
            # 5 % des voyages ont un problème signalé (retard, panne, accès impossible, refus client...)
            if random_generator.random() < .05:
                problem_id = self.id_generator("VOYA_PB")
                problem_type = random_generator.choice(["RETARD", "PANNE", "ACCES", "REFUS", "DOC", "QTE"])
                base = {"ID": problem_id, "AGEN": phase["COND1"] or random_generator.choice(dims.pools["SEDENT"]), "VOYA": phase["VOYA"], "SEQC": phase["SEQC"][-1],
                        # Type de problème (liste de valeurs) et description fictive.
                        "LSTV_VOYA_PB": dims.lstv_ids[("VOYA_PB", problem_type)],
                        "DESCRIPTION": f"Problème signalé ({problem_type.lower()}) - texte fictif de démonstration"}
                opened_date = phase["dtr_liv"]
                facts["VOYA_PB"].append(("V1", opened_date, dict(base, ETAT=0, CODE_AGEN=base["AGEN"], DATE_MAJ=opened_date)))
                # Dans 80 % des cas, le problème est ensuite mis à jour
                if random_generator.random() < .8:
                    # 1 à 25 jours plus tard
                    updated_date = opened_date + timedelta(days=random_generator.randint(1, 25))
                    # Version 2 : problème traité (état 2), même identifiant (c'est une MISE À JOUR de la ligne).
                    facts["VOYA_PB"].append(("V2", updated_date, dict(base, ETAT=2, CODE_AGEN=random_generator.choice(dims.pools["SEDENT"]), DATE_MAJ=updated_date)))
        return facts

    # Fabrique la ligne OTSU d'une commande ANNULÉE (table des commandes supprimées). C'est la trace de la suppression qu'ORTR n'affiche plus.
    def otsu_row(self, order):
        client = order["c"]
        # La ligne OTSU : commande, date de saisie, exploitant, client, produit, libellé, quantité
        row = {"ORTR": order["ORTR"], "DTDOSI": order["DTDOSI"], "HDOSI": order["HDOSI"], "PORD": rng_choice(self.random_generator, self.dims.pools["SEDENT"]),
               "TYPC_NCD": "C", "OT": order["OT"], "ACTI": order["ACTI"], "PRST": order["PRST"], "CLT": order["CLT"], "EAN": order["EAN"],
               "LIB": self.dims.rows["PROD"][(order["EAN"],)]["DESIGN"], "LIBQTE": f"{order['phases'][0]['qty']} {order['UNIT']}",
               "CLECOME": order["phases"][0]["load_city"]["CLECOM"], "CLECOMD": order["phases"][0]["dest"]["CLECOM"],
               "DTCE1": order["DTCE1"], "DTCD1": order["DTCD1"], "DTSUP": order["DTSUP"], "HSUP": _random_hour(self.random_generator),
               # Agent qui a supprimé, motif d'annulation
               "AGENSUP": rng_choice(self.random_generator, self.dims.pools["SEDENT"]), "ID_MTFA": order["ID_MTFA"], "SOCF": "61",
               "NBCHG2": 1, "NBLIV2": 1, "CONTRAT": "CT0001", "SCONTRAT": None, "REFOMP": None}
        return self.filler.fill("OTSU", row, self.random_generator, order["DTSUP"])


# Petite fonction utilitaire : tire un élément d'une liste.
def rng_choice(random_generator, choices):
    return random_generator.choice(choices)
