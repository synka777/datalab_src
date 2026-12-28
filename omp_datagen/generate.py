#!/usr/bin/env python3
"""Générateur de données FICTIVES au format OMP (projet BI SATM 2.0) - environ 1 M de lignes."""
import argparse
import os
import random
import sys
import time
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from omp_gen.config import Config, month_iter
from omp_gen.dims import Dims
from omp_gen.schema import load_schema
from omp_gen.values import Filler
from omp_gen.writers import Writer

DIM_TABLES = ["ACTI", "AGEN", "CLCM", "CLTS", "COM", "FAMI", "FTEC", "LITG", "LITG_NAT", "LSTV", "MTFA", "PAYS",
              "PROD", "PRST", "PSTE", "R119", "REMQ", "SCCM", "SCTE", "TITR", "TRAC", "TYPC"]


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
    writer = Writer(config.out, schema, None, random_generator)
    oracle_output_dir = os.path.join(config.out, "oracle_omp")
    months = list(month_iter(config.start, config.end))

    init_tag = f"{config.start.year}{config.start.month:02d}{config.start.day:02d}"
    for table_name in DIM_TABLES:
        writer.write_table(table_name, list(dims.rows.get(table_name, {}).values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_INIT_{init_tag}.csv"), inject=False)
    dims.pop_changes()

    for year, month in months:
        if (year, month) != months[0]:
            dims.evolve(year, month, date(year, month, 1))
        month_tag = f"{year}{month:02d}"
        for table_name, changed_rows in dims.pop_changes().items():
            writer.write_table(table_name, list(changed_rows.values()), os.path.join(oracle_output_dir, table_name, f"{table_name}_{month_tag}.csv"), inject=False)
        print(f"{month_tag} : référentiels écrits | {time.time() - start_time:5.0f}s", flush=True)

    writer.close()
    total_rows = sum(writer.volumes.values())
    print(f"\nTerminé : {total_rows:,} lignes en {time.time() - start_time:.0f}s -> {config.out}".replace(",", " "))


if __name__ == "__main__":
    main()
