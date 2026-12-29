
"""Sources hors Oracle : fichiers Excel (agences, budget) et endpoint API de l'indice gazole - données fictives."""
import json
import os
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from .config import MONTH_FACTOR, month_iter
from .dims import AGENCES, NOMS, PRENOMS

MOIS_FR = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def gazole_index(config, random_generator):
    """Indice gazole mensuel FICTIF (base 150 = pas de surcharge)."""
    index_by_month, current_value = {}, 168.0
    for year, month in month_iter(config.start, config.end):
        current_value = max(135.0, min(195.0, current_value * random_generator.uniform(.97, 1.03)))
        index_by_month[(year, month)] = round(current_value, 1)
    return index_by_month


def write_gazole_api(path, index_by_month):
    """Indice gazole exposé comme un endpoint de l'API REST (GET /indice_gazole).

    Remplace l'ancienne page web à scraper : mêmes valeurs, mais servies en JSON par l'API,
    à côté de l'endpoint des problèmes voyage (voya_pb). Les valeurs alimentent toujours la
    surcharge gazole facturée (TAXD, FRNT = 'GAZ'), donc l'API et la base se recoupent.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body = {
        "indice": "Indice gazole professionnel",
        "base": "100 = 2010",
        "periodicite": "mensuelle",
        "mise_a_jour": date.today().isoformat(),
        "avertissement": "Données FICTIVES générées pour un exercice de data engineering.",
        "total_items": len(index_by_month),
        "items": [{"periode": f"{year}-{month:02d}", "valeur": value} for (year, month), value in sorted(index_by_month.items(), reverse=True)],
    }
    with open(path, "w", encoding="utf-8") as json_file:
        json.dump(body, json_file, ensure_ascii=False, indent=1)


def write_agences_xlsx(path, random_generator):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Agences"
    worksheet.append(["Code agence OMP", "Code agence SAP", "Libellé agence", "Code postal", "Ville", "Responsable", "Date ouverture", "Active"])
    for cell in worksheet[1]:
        cell.font = Font(bold=True)
    for agency_index, (code, city_name, postal_code) in enumerate(AGENCES):
        worksheet.append([code, f"FR{10 + agency_index}", f"AGENCE {city_name}" if code != "07" else "AGENCE TECHNIQUE (NE PAS UTILISER)", postal_code,
                          city_name if code != "07" else "CHAMBERY", f"{random_generator.choice(PRENOMS).title()} {random_generator.choice(NOMS).title()}",
                          date(1995 + random_generator.randint(0, 20), random_generator.randint(1, 12), 1), "Oui" if code != "07" else "Non"])
    workbook.save(path)


def write_budget_xlsx(folder, config, dims, random_generator):
    """Budget de CA par client et par mois, au format 'tableur métier' (en k€, mois en colonnes)."""
    os.makedirs(folder, exist_ok=True)
    top_clients = sorted(dims.rows["CLTS"].values(), key=lambda client_row: -client_row["_W"])[:150]
    total_weight = sum(client_row["_W"] for client_row in dims.rows["CLTS"].values())
    monthly_revenue = config.orders_per_workday * 21 * 340        # CA mensuel moyen estimé (€)
    for year in range(config.start.year, config.end.year + 2):
        if year > config.end.year + 1:
            break
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = f"Budget {year}"
        worksheet["A1"] = f"BUDGET CHIFFRE D'AFFAIRES TRANSPORT {year} - en k€ HT"
        worksheet["A1"].font = Font(bold=True, size=14)
        worksheet["A2"] = "Document de travail contrôle de gestion - données fictives"
        worksheet.append([])
        worksheet.append(["Agence", "Code client", "Client"] + [f"{MOIS_FR[month_index]} {year % 100:02d}" for month_index in range(12)] + ["Total"])
        for cell in worksheet[4]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="305496")
        growth = (1 + config.yearly_growth) ** (year - config.start.year)
        for client_row in top_clients:
            share = client_row["_W"] / total_weight
            monthly_amounts = [round(share * monthly_revenue * MONTH_FACTOR[month_index + 1] * growth * random_generator.uniform(.9, 1.15) / 1000, 1) for month_index in range(12)]
            row_number = worksheet.max_row + 1
            worksheet.append([client_row["_AGCE"], client_row["CLT"], client_row["ENS1"]] + monthly_amounts + [f"=SUM(D{row_number}:O{row_number})"])
        worksheet.append([])
        last_row = worksheet.max_row
        worksheet.append(["", "", "TOTAL"] + [f"=SUM({chr(68 + month_index)}5:{chr(68 + month_index)}{last_row - 1})" for month_index in range(12)] + [f"=SUM(P5:P{last_row - 1})"])
        workbook.save(os.path.join(folder, f"BUDGET_CA_{year}.xlsx"))
