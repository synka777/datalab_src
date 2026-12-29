
"""Tables de faits : commandes (OT) et tout ce qui en découle.

Chaque commande est d'abord simulée en entier ("vérité" : création, réalisation,
facturation client). Elle est ensuite "rendue" à une date
d'extraction donnée : seuls les événements passés à cette date sont visibles.
Une commande qui évolue après le mois de sa création est donc ré-extraite le mois
de son évolution (même clé, valeurs mises à jour) -> cas réel de MERGE.
"""
from datetime import date, timedelta

from .config import month_end
from .dims import ACTIVITES, ACTI_WEIGHTS, AGENCES

UNIT_BY_ACTIVITY = {a[0]: a[4] for a in ACTIVITES}
QUANTITY_RANGE_BY_UNIT = {"T": (18, 29.5), "M3": (5, 9), "PA": (14, 26), "H": (3, 10)}
UNIT_CODE = {"T": "TO", "M3": "M3", "PA": "PA", "H": "HE"}   # code unité OMP (2 car.)


class IdSequence:
    def __init__(self):
        self.counters = {"ORTR": 4_000_000, "OT": 7_000_000, "OTTP": 2_000_000, "VOYA": 3_000_000, "SEQC": 5_000_000,
                         "TAXD": 9_000_000, "TAXE": 600_000, "FAC": 2_300_000, "VOYA_PB": 1}

    def __call__(self, counter_name):
        self.counters[counter_name] += 1
        return self.counters[counter_name]


def _random_hour(random_generator):
    return round(random_generator.randint(5, 17) + random_generator.choice([0, .25, .5, .75]), 2)


class Facts:
    def __init__(self, config, dims, filler, random_generator, gazole):
        self.config, self.dims, self.filler, self.random_generator, self.gazole = config, dims, filler, random_generator, gazole
        self.id_generator = IdSequence()
        self.queue = {}          # (année, mois) -> [commandes] à ré-extraire
        self.open_customer_invoices = {}            # (client facturé, année, mois) -> facture client en cours
        self.loading_sites = {}        # agence -> sites de chargement
        for agency_code, city_name, postal_code in AGENCES:
            self.loading_sites[agency_code] = [(f"P{agency_code}{site_index}", f"{site_type} {city_name}", postal_code) for site_index, site_type in
                                               enumerate(["CIMENTERIE", "CARRIERE", "CENTRALE", "DEPOT"][:random_generator.randint(2, 4)])]
        self.activity_codes = [activity_code for activity_code, weight in ACTI_WEIGHTS.items() if weight]
        self.activity_weights = [ACTI_WEIGHTS[agency_code] for agency_code in self.activity_codes]

    def new_order(self, order_date, cancelled=False):
        random_generator, dims, pools = self.random_generator, self.dims, self.dims.pools
        clients = dims.rows["CLTS"]
        if not hasattr(self, "_client_weights") or self._client_count != len(pools["CLTS"]):
            self._client_codes = pools["CLTS"]
            self._client_weights = [clients[(client_code,)]["_W"] for client_code in self._client_codes]
            self._client_count = len(self._client_codes)
        client_code = random_generator.choices(self._client_codes, self._client_weights)[0]
        client = clients[(client_code,)]
        activity = random_generator.choices(self.activity_codes, self.activity_weights)[0]
        unit = UNIT_BY_ACTIVITY[activity]
        agency = client["_AGCE"] if random_generator.random() < .85 else random_generator.choice(pools["AGCE"])
        if random_generator.random() < .012:
            agency = "07"                                       # agence technique (à exclure)
        order_type = random_generator.choices(["C", "A", "H", "G"], [93, 2.5, 3, 1.5])[0]
        entry_hour = _random_hour(random_generator)
        planned_loading_date = order_date + timedelta(days=random_generator.choices([0, 1, 2, 3, 5, 7, 10], [10, 35, 22, 12, 9, 7, 5])[0])
        phase_count = 2 if random_generator.random() < .06 else 1
        order = {"ORTR": self.id_generator("ORTR"), "OT": self.id_generator("OT"), "DTDOSI": order_date, "HDOSI": entry_hour, "CLT": client_code, "c": client,
                 "ACTI": activity, "UNIT": unit, "EAN": random_generator.choice(dims.prod_by_acti[activity]), "AGCE": agency, "TYPC": order_type,
                 "PRST": random_generator.choices(["TL", "TP", "NAV", "MAN", "ATT", "POMP", "URG"] + (["BAS"] if order_date >= date(2025, 6, 1) else []),
                                                  [55, 12, 10, 5, 4, 3, 4] + ([7] if order_date >= date(2025, 6, 1) else []))[0],
                 "DTCE1": planned_loading_date, "cancelled": cancelled, "phases": []}
        order["INTER"] = "I" if random_generator.random() < .03 else "N"
        delay_days = random_generator.choices([0, 0, 0, 1, 2], [60, 15, 10, 10, 5])[0]
        is_realised = not cancelled and random_generator.random() > .015
        order["DTR1"] = planned_loading_date + timedelta(days=delay_days) if is_realised else None
        if order["DTR1"] and order["DTR1"] > self.config.end + timedelta(days=60):
            order["DTR1"] = None
        site = random_generator.choice(self.loading_sites[agency])
        load_city = dims.cities_by_cp.get(site[2]) or dims._city()
        total_price = 0.0
        for phase_index in range(phase_count):
            is_subcontracted = random_generator.random() < .3
            subcontractor = None
            if is_subcontracted:
                subcontractor = random_generator.choice(pools["AFFRETE"])
            elif random_generator.random() < .01:
                subcontractor = "TLS"                                   # fournisseur par défaut (à exclure)
            if order["INTER"] == "I":
                destination = random_generator.choice([city for city in dims.cities if city["PAYS"] != 250])
                distance_km = random_generator.uniform(220, 620)
            else:
                destination = dims._city() if random_generator.random() < .25 else dims.cities_by_cp.get(client["CP"]) or dims._city()
                distance_km = random_generator.choices([random_generator.uniform(8, 60), random_generator.uniform(60, 180), random_generator.uniform(180, 450)], [62, 31, 7])[0]
            min_quantity, max_quantity = QUANTITY_RANGE_BY_UNIT[unit]
            quantity = round(random_generator.uniform(min_quantity, max_quantity), 2) if unit in ("T", "M3") else float(random_generator.randint(int(min_quantity), int(max_quantity)))
            price = round(70 + distance_km * 2 * random_generator.uniform(1.9, 2.6), 2)
            if activity == "LOC":
                price = round(quantity * random_generator.uniform(62, 78), 2)
            if order_type == "G":
                price = 0.0
            ottp_id, voya_id = self.id_generator("OTTP"), self.id_generator("VOYA")
            sequence_ids = [self.id_generator("SEQC"), self.id_generator("SEQC")]
            if random_generator.random() < .07:
                sequence_ids.append(self.id_generator("SEQC"))               # livraison multi-points
            transit_days = 0 if distance_km < 250 else 1
            delivery_date = order["DTR1"] + timedelta(days=transit_days) if order["DTR1"] else None
            if delivery_date and phase_index == 1:
                delivery_date += timedelta(days=1)
            subcontractor_cost = round(price * random_generator.uniform(.74, .9), 2) if subcontractor and subcontractor != "TLS" else 0.0
            phase = {"OTTP": ottp_id, "VOYA": voya_id, "SEQC": sequence_ids, "aff": subcontractor, "km": round(distance_km, 1), "qty": quantity, "price": price,
                     "mttraf": subcontractor_cost, "dest": destination, "load": site, "load_city": load_city, "dtr_liv": delivery_date,
                     "TRAC": None if subcontractor else random_generator.choice(pools["TRAC"]), "REMQ": None if subcontractor else random_generator.choice(pools["REMQ"]),
                     "COND1": None if subcontractor else random_generator.choice(pools["COND"]), "hload": _random_hour(random_generator), "qloss": random_generator.uniform(.97, 1.0)}
            total_price += price
            order["phases"].append(phase)
        if order_type == "A":                                       # avoir : montant négatif partiel
            for phase in order["phases"]:
                phase["price"] = -round(phase["price"] * random_generator.uniform(.05, .3), 2)
        order["DTCD1"] = order["phases"][-1]["dtr_liv"] or planned_loading_date
        last_delivery_date = max((phase["dtr_liv"] for phase in order["phases"] if phase["dtr_liv"]), default=None)
        order["last_liv"] = last_delivery_date
        order["DTFAC"] = month_end(last_delivery_date.year, last_delivery_date.month) if last_delivery_date and order_type not in ("H", "G") else None
        if order["DTFAC"] and random_generator.random() < .04:                # facturation tardive
            next_date = order["DTFAC"] + timedelta(days=5)
            order["DTFAC"] = month_end(next_date.year, next_date.month)
        if cancelled:
            order["DTSUP"] = order_date + timedelta(days=random_generator.randint(0, 4))
            order["ID_MTFA"] = random_generator.choice(pools["MTFA"])
        order["events"] = sorted({event_date for event_date in [order_date, last_delivery_date, order["DTFAC"], order.get("DTSUP")] if event_date})
        order["fixed"] = {}    # valeurs tirées une fois pour toutes (stabilité entre ré-extractions)
        return order

    def extraction_months(self, order):
        return sorted({(event_date.year, event_date.month) for event_date in order["events"] if event_date <= self.config.end})

    def render(self, order, cutoff):
        """Renvoie {table: [rows]} pour la commande telle que vue au `cutoff`."""
        random_generator, filler = self.random_generator, self.filler
        out = {"ORTR": [], "OTTP": [], "VOYA": [], "SEQC": []}
        is_visible = lambda event_date: event_date is not None and event_date <= cutoff
        client = order["c"]
        if order["cancelled"] and is_visible(order["DTSUP"]):
            return out                                        # supprimée d'ORTR -> part dans OTSU
        is_realised = is_visible(order["last_liv"])
        is_invoiced = is_visible(order["DTFAC"])
        billing_state = "F" if is_invoiced else ("P" if is_realised and order["TYPC"] not in ("H", "G") else None)
        net_amount = round(sum(phase["price"] for phase in order["phases"]), 2)
        first_phase = order["phases"][0]
        stable_values = order["fixed"]
        ortr_row = {"ORTR": order["ORTR"], "OT": order["OT"], "DTDOSI": order["DTDOSI"], "HDOSI": order["HDOSI"], "TYPC_NCD": order["TYPC"],
                    "AGCE": order["AGCE"], "EAN": order["EAN"], "LIB": self.dims.rows["PROD"][(order["EAN"],)]["DESIGN"], "CLT": order["CLT"],
                    "ACTI": order["ACTI"], "PRST": order["PRST"], "ETATF": billing_state, "TITR": stable_values.setdefault("TITR", random_generator.choice(["T01", "T01", "T02", "T03"])),
                    "TIPF": f"PF{order['AGCE']}", "DTFAC": order["DTFAC"] if is_invoiced else None, "TAXA": "GR" if order["TYPC"] == "G" else None,
                    "ETATT": "T" if is_invoiced else None, "ETATR": "V" if is_realised else None, "MTNET": net_amount,
                    "TYPC_MRD": stable_values.setdefault("MRD", random_generator.choices(["TE", "ML", "ED", "PO"], [30, 40, 20, 10])[0]),
                    "CONTRAT": stable_values.setdefault("CONTRAT", random_generator.choice(["CT0001", "CT0002", "CT0003", "CT0010", "CT0042"])),
                    "ALRE": "T" if len(order["phases"]) > 1 else "A", "INTER": order["INTER"], "EXPRT": "E" if order["INTER"] == "I" else None,
                    "ACOM": client["ACOM"], "APAF": None, "REFDOS": stable_values.setdefault("REFDOS", f"DOS{random_generator.randint(100000, 999999)}"),
                    "CDECLT": stable_values.setdefault("CDECLT", f"BC-{random_generator.randint(1000000, 9999999)}"),
                    "REFCDE": stable_values.setdefault("REFCDE", random_generator.choice([None, None, "CHANTIER A", "LOT 2", "URGENT", "PHASE 3"])),
                    "DTCE1": order["DTCE1"], "DTCD1": order["DTCD1"], "RECEP": stable_values.setdefault("RECEP", f"Q{random_generator.randint(1000000, 9999999)}" if order["ACTI"] in ("CIM", "BPE", "CEN", "CHX") else None),
                    "PORD": stable_values.setdefault("PORD", random_generator.choice(self.dims.pools["SEDENT"])), "NBPT2": sum(len(phase["SEQC"]) for phase in order["phases"]),
                    "NBCHG2": len(order["phases"]), "NBLIV2": sum(len(phase["SEQC"]) - 1 for phase in order["phases"]),
                    "SEQCE": first_phase["SEQC"][0], "SEQCD": order["phases"][-1]["SEQC"][-1], "CMR": f"CMR{order['OT']}",
                    "FAC": order.get("FAC") if is_invoiced else None, "TAXE": order.get("TAXE") if is_invoiced else None,
                    "DTTF": order["last_liv"] if is_realised else None, "KMSTA": round(sum(phase["km"] for phase in order["phases"]), 1),
                    "SOCF": "61", "VE": first_phase["load_city"]["VILLE"], "VD": first_phase["dest"]["VILLE"], "LIBQTE": f"{first_phase['qty']} {order['UNIT']}",
                    "MMEXN": None, "AGENU": stable_values.get("PORD"), "SCONTRAT": None, "SCONTRAT2": None, "CONTRAT2": None,
                    "AFFAIRE_ID": None, "ID_CONTRAT_LIGNE": None, "TARIF": f"TF{order['ACTI']}", "DTDOS": order["DTDOSI"]}
        out["ORTR"].append(self._fill_fixed("ORTR", ortr_row, order, order["DTDOSI"]))
        for phase_index, phase in enumerate(order["phases"]):
            is_phase_delivered = is_visible(phase["dtr_liv"])
            destination, loading_city = phase["dest"], phase["load_city"]
            phase_status = ("LIVRE" if is_phase_delivered else ("ENCOURS" if is_visible(order["DTR1"]) else ("PLANIF" if is_visible(order["DTCE1"] - timedelta(days=1)) else "CREE")))
            if is_phase_delivered and is_invoiced:
                phase_status = "CLOT"
            ottp_row = {"OTTP": phase["OTTP"], "ORTR": order["ORTR"], "OT": order["OT"], "VOYA": phase["VOYA"], "SEQCE": phase["SEQC"][0], "SEQCD": phase["SEQC"][-1],
                        "TRAC": phase["TRAC"], "REMQ": phase["REMQ"], "COND1": phase["COND1"], "COND2": None, "AFFRETE": phase["aff"], "AGCE": order["AGCE"],
                        "DTR1": order["DTR1"] if is_visible(order["DTR1"]) else None, "DTR2": phase["dtr_liv"] if is_phase_delivered else None, "CPE": loading_city["CP"], "VE": loading_city["VILLE"],
                        "CPD": destination["CP"], "VD": destination["VILLE"], "CLT": order["CLT"], "MTNET": phase["price"], "MTTRAF": phase["mttraf"],
                        "MTACTR": phase["mttraf"], "KMS": int(phase["km"]), "LG": phase_index + 1, "TAFE": None,
                        "LSTV_STATUT_OTTP": self.dims.lstv_ids[("DASH", phase_status)], "ETATV": "V" if is_phase_delivered else "N",
                        "CO2_PREV": int(phase["km"] * 2 * .82), "CO2_REEL": int(phase["km"] * 2 * .82 * random_generator.uniform(.9, 1.1)) if is_phase_delivered else None,
                        "MMEX": None, "TIPF": f"PF{order['AGCE']}", "MTTR": None, "OTTPR": None}
            out["OTTP"].append(self._fill_fixed("OTTP", ottp_row, order, order["DTDOSI"], f"OTTP{phase_index}"))
            voya_row = {"VOYA": phase["VOYA"], "ORTR": order["ORTR"], "OT": order["OT"], "ACTI": order["ACTI"], "TYPC_VOY": "N", "AFFRETE": phase["aff"],
                        "TRAC": phase["TRAC"], "REMQ": phase["REMQ"], "COND1": phase["COND1"], "COND2": None,
                        "DT1": phase["dtr_liv"] if is_phase_delivered else None, "DT2": phase["dtr_liv"] if is_phase_delivered else None,
                        "H1": phase["hload"] if is_phase_delivered else None, "H2": round(min(phase["hload"] + 1.5, 23.5), 2) if is_phase_delivered else None,
                        "CP1": loading_city["CP"], "CP2": destination["CP"], "V1": loading_city["VILLE"], "V2": destination["VILLE"],
                        "CLECOM1": loading_city["CLECOM"], "CLECOM2": destination["CLECOM"], "ETAT": "R" if is_phase_delivered else "N",
                        "SEQC1": phase["SEQC"][0], "SEQC2": phase["SEQC"][-1], "ETATF": billing_state, "TAFE": None,
                        "MTTRAF": phase["mttraf"], "MTACTR": phase["mttraf"], "MTNET": phase["price"],
                        "COUTP": round(phase["km"] * 2 * 1.65, 2) if not phase["aff"] else 0.0, "KMS": int(phase["km"] * 2), "KMST": int(phase["km"] * 2),
                        "PRST": order["PRST"], "AGCE": order["AGCE"], "NATIONAL": "N" if order["INTER"] == "I" else "O", "MMEX": None, "MMEXN": None,
                        "VTET": None, "TPS": round(phase["km"] * 2 / 55 + 1.2, 2), "TITREPF": ortr_row["TITR"]}
            out["VOYA"].append(self._fill_fixed("VOYA", voya_row, order, order["DTDOSI"], f"VOYA{phase_index}"))
            for sequence_index, sequence_id in enumerate(phase["SEQC"]):
                is_loading_point = sequence_index == 0
                location = loading_city if is_loading_point else destination
                planned_date = order["DTCE1"] if is_loading_point else (order["DTCE1"] + (phase["dtr_liv"] - order["DTR1"] if phase["dtr_liv"] else timedelta(0)))
                actual_date = (order["DTR1"] if is_loading_point else phase["dtr_liv"])
                is_reached = is_visible(actual_date)
                planned_hour = phase["hload"] if is_loading_point else round(min(phase["hload"] + 2, 21), 2)
                quantity = phase["qty"] if sequence_index < 2 or not phase["SEQC"][2:] else round(phase["qty"] / 2, 2)
                seqc_row = {"SEQC": sequence_id, "OT": order["OT"], "OTTP": phase["OTTP"], "VOYA": phase["VOYA"],
                            "PTLG": phase["load"][0] if is_loading_point else f"{order['CLT']}K{sequence_index}", "CLTPT": None if is_loading_point else order["CLT"],
                            "CP": location["CP"], "VILLE": location["VILLE"], "CLECOM": location["CLECOM"], "PAYS": location["PAYS"],
                            "ACTV": order["ACTI"][:3], "ENS1": phase["load"][1] if is_loading_point else f"CHANTIER {order['c']['ENS1']}"[:40],
                            "ADR1": f"{(sequence_id % 200) + 1} {'ZI' if is_loading_point else 'RUE DU CHANTIER'}", "DTC1": planned_date, "HC1": planned_hour,
                            "DTC2": planned_date, "HC2": round(min(planned_hour + 2, 22), 2),
                            "DTR1": actual_date if is_reached else None, "HR1": round(planned_hour + (sequence_id % 7) / 4 - .5, 2) if is_reached else None,
                            "DTR2": actual_date if is_reached else None, "HR2": round(planned_hour + 1 + (sequence_id % 5) / 4, 2) if is_reached else None,
                            "TYPC_NCH": "Q" if ortr_row["RECEP"] else None, "LIBQTE": f"{quantity} {order['UNIT']}",
                            "LIBQTER": f"{round(quantity * phase['qloss'], 2)} {order['UNIT']}" if is_reached else None, "EAN": order["EAN"],
                            "ETATC": "C" if is_reached else None, "ALRE": "A", "ETATV": "V" if is_reached else "N",
                            "FM0_BEN": None, "FM0_BEN2": None, "ZONE_ID": None}
                out["SEQC"].append(self._fill_fixed("SEQC", seqc_row, order, order["DTDOSI"], f"SEQC{sequence_id}"))
        return out

    def _fill_fixed(self, table, row, order, reference_date, stable_key_tag=None):
        """Remplit les colonnes génériques une seule fois par objet -> stables entre deux extractions."""
        key = stable_key_tag or table
        generated_columns = order["fixed"].get("_g_" + key)
        if generated_columns is None:
            generated_columns = {}
            row_copy = dict(row)
            self.filler.fill(table, row_copy, self.random_generator, reference_date)
            generated_columns = {column_name: value for column_name, value in row_copy.items() if column_name not in row}
            order["fixed"]["_g_" + key] = generated_columns
        row.update(generated_columns)
        return row

    def invoice_lines(self, order):
        """Lignes de taxation client (TAXD) d'une commande facturée."""
        random_generator = self.random_generator
        net_amount = round(sum(phase["price"] for phase in order["phases"]), 2)
        quantity = sum(phase["qty"] for phase in order["phases"])
        lines = [dict(FRNT="TRP", LIB=f"TRANSPORT {order['ACTI']}", QTE=quantity, UNITE=UNIT_CODE[order["UNIT"]],
                      PU=round(net_amount / quantity, 4) if quantity else 0, MTHT=net_amount, FM0_FRT="TR", FM1_FRT="LT", NATLG="F")]
        if order["TYPC"] == "A":
            return lines
        if random_generator.random() < .3:
            unit_price, hours = round(random_generator.uniform(38, 62), 2), random_generator.choice([.5, 1, 1.5, 2, 3])
            lines.append(dict(FRNT="ATT", LIB="TEMPS D'ATTENTE", QTE=hours, UNITE="HE", PU=unit_price, MTHT=round(unit_price * hours, 2),
                              FM0_FRT="TR", FM1_FRT="MA", NATLG="F"))
        fuel_index = self.gazole.get((order["DTFAC"].year, order["DTFAC"].month), 150)
        surcharge_rate = max(0.0, (fuel_index / 150 - 1) * .3)
        if surcharge_rate > 0 and random_generator.random() < .85:
            line_amount = round(net_amount * surcharge_rate, 2)
            lines.append(dict(FRNT="GAZ", LIB=f"INDEXATION GAZOLE {surcharge_rate * 100:.2f}%", QTE=1, UNITE="FO", PU=line_amount, MTHT=line_amount,
                              FM0_FRT="TX", FM1_FRT="GZ", NATLG="F"))
        if random_generator.random() < .08:
            line_amount = -round(net_amount * .03, 2)
            lines.append(dict(FRNT="REM", LIB="REMISE COMMERCIALE 3%", QTE=1, UNITE="FO", PU=line_amount, MTHT=line_amount, FM0_FRT="RM",
                              FM1_FRT="CO", NATLG="R", TXREM=3.0, MTBASEREM=net_amount))
        if random_generator.random() < .05:
            lines.append(dict(FRNT="TEXTE", LIB="LIVRAISON SELON BON CLIENT", QTE=0, UNITE=None, PU=0, MTHT=0,
                              FM0_FRT=None, FM1_FRT=None, NATLG="M"))
        return lines

    def bill(self, order):
        """Rattache la commande à la facture client du mois (TAXE) et crée ses TAXD."""
        client = order["c"]
        key = (client["FAC_CLT"], order["DTFAC"].year, order["DTFAC"].month)
        invoice = self.open_customer_invoices.get(key)
        if invoice is None:
            invoice = self.open_customer_invoices[key] = {"TAXE": self.id_generator("TAXE"), "FAC": self.id_generator("FAC"), "CLT": client["CLT"], "FAC_CLT": client["FAC_CLT"],
                                                          "RGT_CLT": client["RGT_CLT"], "DTFCT": order["DTFAC"], "ACTI": order["ACTI"], "lines": [],
                                                          "MODRGT": client["MODRGT"], "DELRGT": client["DELRGT"], "nb": 0, "intl": True}
        order["TAXE"], order["FAC"] = invoice["TAXE"], invoice["FAC"]
        invoice["nb"] += 1
        invoice["intl"] &= order["INTER"] == "I"
        for line_number, line in enumerate(self.invoice_lines(order), 1):
            line.update({"ORTR": order["ORTR"], "TAXE": invoice["TAXE"], "TAXD": self.id_generator("TAXD"), "OT": order["OT"], "LG": line_number, "FAC": invoice["FAC"],
                         "CDTVA": 9 if order["INTER"] == "I" else 1, "DEVISE": "EUR", "REEL": "O", "TARIF": f"TF{order['ACTI']}",
                         "SUSTAX": "N", "ENCAIS": "N", "DTACTS": order["last_liv"], "AFAC": "O", "EDITE": "O", "GERE": "O", "ASML": "N"})
            line.setdefault("TXREM", 0.0)
            line.setdefault("MTBASEREM", 0.0)
            invoice["lines"].append(line)

    def close_invoices(self, year, month):
        """Factures client du mois -> lignes TAXE + TAXD."""
        invoice_headers, invoice_line_rows = [], []
        for key in [invoice_key for invoice_key in self.open_customer_invoices if (invoice_key[1], invoice_key[2]) == (year, month)]:
            invoice = self.open_customer_invoices.pop(key)
            net_total = round(sum(line["MTHT"] for line in invoice["lines"]), 2)
            vat_amount = 0.0 if invoice["intl"] else round(net_total * .2, 2)
            row = {"TAXE": invoice["TAXE"], "CLT": invoice["CLT"], "FAC": invoice["FAC"], "MODRGT": invoice["MODRGT"], "DELRGT": invoice["DELRGT"],
                   "DTFCT": invoice["DTFCT"], "DTPRF": invoice["DTFCT"], "SOCF": "61", "ETAT": "E", "TXCD": 9 if invoice["intl"] else 1,
                   "MTNET": net_total, "ETATV": "V", "ETATM": "N", "MTTTC": round(net_total + vat_amount, 2), "NBROT": invoice["nb"], "DVFCT": "EUR",
                   "DVSCT": "EUR", "MTEXO": net_total if invoice["intl"] else 0.0, "MTTVA": vat_amount, "FAC_CLT": invoice["FAC_CLT"],
                   "RGT_CLT": invoice["RGT_CLT"], "VFTRF": "V", "DTTRF": invoice["DTFCT"] + timedelta(days=self.random_generator.randint(1, 6)),
                   "ACTI": invoice["ACTI"], "ENCAIS": "N", "ISMANDATE": 0,
                   "COMMENTAIRE": None, "FE_TYPE_FACTURE": "380" if net_total >= 0 else "381", "AVOIR": None,
                   "INVOICE_ID": f"INV-{invoice['FAC']}", "TECHNICAL_STATUS": "SENT" if invoice["DTFCT"] >= date(2026, 9, 1) else None}
            invoice_headers.append(self.filler.fill("TAXE", row, self.random_generator, invoice["DTFCT"]))
            for line in invoice["lines"]:
                invoice_line_rows.append(self.filler.fill("TAXD", line, self.random_generator, invoice["DTFCT"]))
        return invoice_headers, invoice_line_rows

    def side_facts(self, order):
        """Événements secondaires d'une commande réalisée : problèmes de voyage."""
        random_generator, dims = self.random_generator, self.dims
        facts = {"VOYA_PB": []}
        if not order["last_liv"]:
            return facts
        for phase in order["phases"]:
            if not phase["dtr_liv"]:
                continue
            if random_generator.random() < .05:
                problem_id = self.id_generator("VOYA_PB")
                problem_type = random_generator.choice(["RETARD", "PANNE", "ACCES", "REFUS", "DOC", "QTE"])
                base = {"ID": problem_id, "AGEN": phase["COND1"] or random_generator.choice(dims.pools["SEDENT"]), "VOYA": phase["VOYA"], "SEQC": phase["SEQC"][-1],
                        "LSTV_VOYA_PB": dims.lstv_ids[("VOYA_PB", problem_type)],
                        "DESCRIPTION": f"Problème signalé ({problem_type.lower()}) - texte fictif de démonstration"}
                opened_date = phase["dtr_liv"]
                facts["VOYA_PB"].append(("V1", opened_date, dict(base, ETAT=0, CODE_AGEN=base["AGEN"], DATE_MAJ=opened_date)))
                if random_generator.random() < .8:
                    updated_date = opened_date + timedelta(days=random_generator.randint(1, 25))
                    facts["VOYA_PB"].append(("V2", updated_date, dict(base, ETAT=2, CODE_AGEN=random_generator.choice(dims.pools["SEDENT"]), DATE_MAJ=updated_date)))
        return facts

    def otsu_row(self, order):
        client = order["c"]
        row = {"ORTR": order["ORTR"], "DTDOSI": order["DTDOSI"], "HDOSI": order["HDOSI"], "PORD": rng_choice(self.random_generator, self.dims.pools["SEDENT"]),
               "TYPC_NCD": "C", "OT": order["OT"], "ACTI": order["ACTI"], "PRST": order["PRST"], "CLT": order["CLT"], "EAN": order["EAN"],
               "LIB": self.dims.rows["PROD"][(order["EAN"],)]["DESIGN"], "LIBQTE": f"{order['phases'][0]['qty']} {order['UNIT']}",
               "CLECOME": order["phases"][0]["load_city"]["CLECOM"], "CLECOMD": order["phases"][0]["dest"]["CLECOM"],
               "DTCE1": order["DTCE1"], "DTCD1": order["DTCD1"], "DTSUP": order["DTSUP"], "HSUP": _random_hour(self.random_generator),
               "AGENSUP": rng_choice(self.random_generator, self.dims.pools["SEDENT"]), "ID_MTFA": order["ID_MTFA"], "SOCF": "61",
               "NBCHG2": 1, "NBLIV2": 1, "CONTRAT": "CT0001", "SCONTRAT": None, "REFOMP": None}
        return self.filler.fill("OTSU", row, self.random_generator, order["DTSUP"])


def rng_choice(random_generator, choices):
    return random_generator.choice(choices)
