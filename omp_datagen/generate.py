#!/usr/bin/env python3
"""Générateur de données FICTIVES au format OMP (projet BI SATM 2.0) - environ 1 M de lignes."""
import argparse
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from omp_gen.config import Config, month_iter
from omp_gen.schema import load_schema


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
    schema = load_schema(os.path.join(os.path.dirname(os.path.abspath(__file__)), "metadata"))
    months = list(month_iter(config.start, config.end))
    print(f"{len(schema)} tables dans le schéma, {len(months)} mois à générer ({config.start} -> {config.end})")


if __name__ == "__main__":
    main()
