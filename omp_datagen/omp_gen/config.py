
"""Paramètres globaux et calendrier d'activité (saisonnalité)."""
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class Config:
    start: date = date(2023, 1, 1)          # début de l'historique simulé
    end: date = date(2026, 11, 30)          # fin (dernière extraction)
    orders_per_workday: float = 580.0       # volume moyen de commandes (OT) par jour ouvré "normal"
    yearly_growth: float = 0.04             # croissance d'activité annuelle
    error_rate: float = 0.02                # part des lignes portant une anomalie injectée
    file_error_count: int = 12              # nb de fichiers volontairement "cassés" (structure)
    seed: int = 42
    out: str = "output"


_FIXED = [(1, 1), (5, 1), (5, 8), (7, 14), (8, 15), (11, 1), (11, 11), (12, 25)]
_MOBILE = {  # lundi de Pâques, Ascension, lundi de Pentecôte
    2023: [(4, 10), (5, 18), (5, 29)],
    2024: [(4, 1), (5, 9), (5, 20)],
    2025: [(4, 21), (5, 29), (6, 9)],
    2026: [(4, 6), (5, 14), (5, 25)],
}


def is_holiday(day: date) -> bool:
    return (day.month, day.day) in _FIXED or (day.month, day.day) in _MOBILE.get(day.year, [])


MONTH_FACTOR = {1: .80, 2: .90, 3: 1.05, 4: 1.10, 5: 1.05, 6: 1.12,
                7: 1.00, 8: .62, 9: 1.10, 10: 1.12, 11: 1.00, 12: .78}


def day_factor(day: date, config: Config) -> float:
    """Coefficient multiplicateur du volume de commandes pour un jour donné."""
    if is_holiday(day):
        return 0.05
    if (day.month == 12 and day.day >= 24) or (day.month == 1 and day.day <= 2):
        return 0.12                                  # trêve des confiseurs
    weekday_index = day.weekday()
    weekday_factor = {5: 0.22, 6: 0.03}.get(weekday_index, 1.0)              # samedi / dimanche
    years = (day - config.start).days / 365.25
    return weekday_factor * MONTH_FACTOR[day.month] * (1 + config.yearly_growth) ** years


def month_iter(start: date, end: date):
    year, month = start.year, start.month
    while date(year, month, 1) <= end:
        yield year, month
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)


def month_end(year: int, month: int) -> date:
    return (date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)) - timedelta(days=1)


def days_of_month(year: int, month: int, config: Config):
    day = date(year, month, 1)
    while day.month == month and day <= config.end:
        if day >= config.start:
            yield day
        day += timedelta(days=1)
