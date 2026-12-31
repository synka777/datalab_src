#!/usr/bin/env python3
"""Générateur de données FICTIVES au format OMP (projet BI SATM 2.0) - environ 5 M de lignes.

Simule ~4 ans d'activité continue (saisonnalité, jours fériés, trêve de Noël, croissance),
produit des extractions mensuelles telles qu'un middleware les déposerait (fichiers par
table et par mois, mises à jour incluses), deux sources hors Oracle (API JSON et fichiers Excel)
et injecte des anomalies de qualité tracées dans output/_verite_terrain/.

Usage :
    python3 generate.py                      # paramètres par défaut
    python3 generate.py --orders 200 --error-rate 0.05 --start 2024-01-01 --out ./out
"""
import argparse
import os
import random
import sys
import time
from collections import defaultdict
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from omp_gen.anomalies import Injector
from omp_gen.config import Config, day_factor, days_of_month, month_end, month_iter   # noqa: E402
from omp_gen.dims import Dims         
from omp_gen.extras import gazole_index, write_agences_xlsx, write_budget_xlsx, write_gazole_api  # noqa: E402
from omp_gen.facts import Facts       
from omp_gen.schema import load_schema
from omp_gen.values import Filler, format_value
from omp_gen.writers import FILE_ANOMALIES, Writer

FACT_TABLES = ["ORTR", "OTTP", "VOYA", "SEQC", "TAXE", "TAXD", "OTSU"]
DIM_TABLES = ["ACTI", "AGEN", "CLTS", "PROD", "PRST"]
VOYA_NEW_COL_FROM = (2026, 3)        # évolution de schéma : nouvelle colonne dans VOYA


def main():
    argument_parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    argument_parser.add_argument("--start", default="2023-01-01")
    argument_parser.add_argument("--end", default="2026-11-30")
    argument_parser.add_argument("--orders", type=float, default=Config.orders_per_workday, help="commandes par jour ouvré normal")
    argument_parser.add_argument("--error-rate", type=float, default=Config.error_rate)
    argument_parser.add_argument("--seed", type=int, default=Config.seed)
    argument_parser.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    arguments = argument_parser.parse_args()
    config = Config(start=date.fromisoformat(arguments.start), end=date.fromisoformat(arguments.end), orders_per_workday=arguments.orders,
                    error_rate=arguments.error_rate, seed=arguments.seed, out=arguments.out)
    start_time = time.time()
    random_generator = random.Random(config.seed)
    schema = load_schema(os.path.join(os.path.dirname(os.path.abspath(__file__)), "metadata"))
    pools = {}
    filler = Filler(schema, pools, config.seed)
    dims = Dims(config, schema, filler, random_generator)
    dims.build_initial()
    gazole_indexes = gazole_index(config, random_generator)
    facts = Facts(config, dims, filler, random_generator, gazole_indexes)
    writer = Writer(config.out, schema, Injector(schema, random_generator, config.error_rate), random_generator)
    oracle_output_dir = os.path.join(config.out, "oracle_omp")
    months = list(month_iter(config.start, config.end))

    for _ in range(config.file_error_count):
        year, month = random_generator.choice(months[1:])
        table_name = random_generator.choice(["ORTR", "VOYA", "SEQC", "TAXD", "OTTP"])
        writer.planned_file_errors[(table_name, f"{table_name}_{year}{month:02d}.csv")] = random_generator.choice(FILE_ANOMALIES)

    write_gazole_api(os.path.join(config.out, "api", "indice_gazole", "indice_gazole.json"), gazole_indexes)
    write_agences_xlsx(os.path.join(config.out, "excel", "REF_AGENCES.xlsx"), random_generator)
    write_budget_xlsx(os.path.join(config.out, "excel"), config, dims, random_generator)
    writer.schema_changes.append((f"{VOYA_NEW_COL_FROM[0]}-{VOYA_NEW_COL_FROM[1]:02d}-01", "VOYA", "AJOUT_COLONNE",
                                  "nouvelle colonne CO2_REEL_KG (émissions réelles du voyage, kg) en fin de fichier"))

    init_tag = f"{config.start.year}{config.start.month:02d}{config.start.day:02d}"
    for table_name in DIM_TABLES:
        writer.write_table(table_name, list(dims.rows.get(table_name, {}).values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_INIT_{init_tag}.csv"))
    dims.pop_changes()

    queue = defaultdict(list)          # (année, mois) -> commandes à (ré)extraire
    side_facts_queue = defaultdict(list)         # (année, mois) -> faits secondaires datés
    emitted = {}                       # (table, pk) -> empreinte de la dernière version émise

    for year, month in months:
        month_last_day = min(month_end(year, month), config.end)
        if (year, month) != months[0]:
            dims.evolve(year, month, date(year, month, 1))
        batch = defaultdict(list)
        for day in days_of_month(year, month, config):
            expected_orders = config.orders_per_workday * day_factor(day, config)
            order_count = max(0, round(random_generator.gauss(expected_orders, expected_orders ** .5))) if expected_orders > 0 else 0
            for _ in range(order_count):
                order = facts.new_order(day, cancelled=random_generator.random() < .03)
                for extraction_month in facts.extraction_months(order):
                    queue[extraction_month].append(order)
        orders_this_month = queue.pop((year, month), [])
        for order in orders_this_month:
            if order["DTFAC"] and (order["DTFAC"].year, order["DTFAC"].month) == (year, month) and not order.get("billed"):
                facts.bill(order)
                order["billed"] = True
        for order in orders_this_month:
            for table, rows in facts.render(order, month_last_day).items():
                pk_cols = schema[table].pk
                for table_row in rows:
                    key = (table,) + tuple(table_row[column_name] for column_name in pk_cols)
                    row_signature = hash(tuple(format_value(table_row.get(column_name)) for column_name in schema[table].colnames))
                    if emitted.get(key) != row_signature:
                        emitted[key] = row_signature
                        batch[table].append(table_row)
            if order["last_liv"] and (order["last_liv"].year, order["last_liv"].month) == (year, month):
                for table, items in facts.side_facts(order).items():
                    filled_rows_by_version = {}
                    for version, event_date, row in items:
                        if event_date > config.end:
                            continue
                        if version == "V2" and "V1" in filled_rows_by_version:
                            row = {**filled_rows_by_version["V1"], **row}
                        else:
                            row = filler.fill(table, row, random_generator, event_date)
                        filled_rows_by_version[version] = row
                        side_facts_queue[(event_date.year, event_date.month)].append((table, row))
            if order["cancelled"] and (order["DTSUP"].year, order["DTSUP"].month) == (year, month):
                batch["OTSU"].append(facts.otsu_row(order))
        customer_invoice_headers, customer_invoice_lines = facts.close_invoices(year, month)
        batch["TAXE"] += customer_invoice_headers
        batch["TAXD"] += customer_invoice_lines
        api_rows = [row for _, row in side_facts_queue.pop((year, month), [])]
        month_tag = f"{year}{month:02d}"
        for table_name in FACT_TABLES:
            extra_columns = None
            if table_name == "VOYA" and (year, month) >= VOYA_NEW_COL_FROM:
                for table_row in batch[table_name]:
                    table_row["CO2_REEL_KG"] = int(table_row["KMS"] * 0.82) if isinstance(table_row.get("KMS"), int) and table_row.get("ETAT") == "R" else None
                extra_columns = ["CO2_REEL_KG"]
            writer.write_table(table_name, batch[table_name], os.path.join(oracle_output_dir, table_name, f"{table_name}_{month_tag}.csv"), extra_cols=extra_columns)
        writer.write_api("VOYA_PB", api_rows, os.path.join(config.out, "api", "voya_pb", str(year), f"{month:02d}"))
        for table_name, changed_rows in dims.pop_changes().items():
            writer.write_table(table_name, list(changed_rows.values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_{month_tag}.csv"))
        print(f"{month_tag} : {sum(len(table_rows) for table_rows in batch.values()):6d} lignes faits | {time.time() - start_time:5.0f}s", flush=True)

    writer.close()
    total_rows = sum(writer.volumes.values())
    print(f"\nTerminé : {total_rows:,} lignes en {time.time() - start_time:.0f}s -> {config.out}".replace(",", " "))
    for table_name, row_count in sorted(writer.volumes.items(), key=lambda item: -item[1]):
        print(f"  {table_name:10s} {row_count:9,d}".replace(",", " "))


if __name__ == "__main__":
    main()
