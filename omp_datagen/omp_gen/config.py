# ============================================================================
# FICHIER : config.py  -  LES RÉGLAGES ET LE CALENDRIER
# ----------------------------------------------------------------------------
# Rôle dans le projet : c'est le "tableau de bord" du générateur.
#   1. La classe Config regroupe tous les paramètres (dates, volume, taux d'erreurs, seed).
#   2. Les fonctions du bas décrivent le calendrier d'activité : combien de commandes
#      on crée chaque jour (jours fériés, week-ends, août, Noël, croissance).
# Aucune donnée n'est créée ici : on dit seulement "combien" et "quand".
# ============================================================================

"""Paramètres globaux et calendrier d'activité (saisonnalité)."""
# On importe l'outil "dataclass" : il fabrique automatiquement une classe qui sert de simple boîte à paramètres.
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
# Config contient TOUS les réglages. generate.py en crée une seule instance, passée ensuite aux autres fichiers.
class Config:
    start: date = date(2023, 1, 1)          # début de l'historique simulé
    end: date = date(2026, 11, 30)          # fin (dernière extraction)
    orders_per_workday: float = 580.0       # volume moyen de commandes (OT) par jour ouvré "normal"
    # Croissance annuelle de l'activité : +4 % de commandes chaque année.
    yearly_growth: float = 0.04             # croissance d'activité annuelle
    # Part des lignes volontairement abîmées (0.02 = 2 %). Utilisé par anomalies.py.
    error_rate: float = 0.02                # part des lignes portant une anomalie injectée
    file_error_count: int = 12              # nb de fichiers volontairement "cassés" (structure)
    # La "graine" du hasard : même graine = exactement les mêmes données à chaque exécution.
    seed: int = 42
    out: str = "output"


# Jours fériés France (fixes + mobiles 2023-2026)
# Jours fériés français qui tombent toujours à la même date : (mois, jour). Ex. (5, 1) = 1er mai.
_FIXED = [(1, 1), (5, 1), (5, 8), (7, 14), (8, 15), (11, 1), (11, 11), (12, 25)]
_MOBILE = {  # lundi de Pâques, Ascension, lundi de Pentecôte
    2023: [(4, 10), (5, 18), (5, 29)],
    2024: [(4, 1), (5, 9), (5, 20)],
    2025: [(4, 21), (5, 29), (6, 9)],
    2026: [(4, 6), (5, 14), (5, 25)],
}


# Répond à la question "ce jour est-il férié ?" (True / False).
def is_holiday(day: date) -> bool:
    # Férié si la date est dans la liste des fériés fixes, OU dans la liste des fériés mobiles de cette année-là.
    return (day.month, day.day) in _FIXED or (day.month, day.day) in _MOBILE.get(day.year, [])


# Saisonnalité BTP / matériaux : creux en août et pendant les fêtes, pic printemps / automne
# Coefficient d'activité par mois (1 = normal). Août = 0,62 (vacances), décembre = 0,78, juin = 1,12 (pic).
# Imite l'activité du BTP : creux l'été et en hiver, pics au printemps et à l'automne.
MONTH_FACTOR = {1: .80, 2: .90, 3: 1.05, 4: 1.10, 5: 1.05, 6: 1.12,
                7: 1.00, 8: .62, 9: 1.10, 10: 1.12, 11: 1.00, 12: .78}


# Calcule le coefficient d'activité d'UN jour précis. Le nombre de commandes du jour = orders_per_workday x ce coefficient.
def day_factor(day: date, config: Config) -> float:
    """Coefficient multiplicateur du volume de commandes pour un jour donné."""
    # Jour férié : presque aucune activité (5 % de la normale).
    if is_holiday(day):
        return 0.05
    # Trêve de Noël : du 24 décembre au 2 janvier, l'activité tombe à 12 %.
    if (day.month == 12 and day.day >= 24) or (day.month == 1 and day.day <= 2):
        return 0.12                                  # trêve des confiseurs
    weekday_index = day.weekday()
    # Samedi = 22 % de l'activité normale, dimanche = 3 %, les autres jours = 100 % (la valeur 1.0 par défaut).
    weekday_factor = {5: 0.22, 6: 0.03}.get(weekday_index, 1.0)              # samedi / dimanche
    # Nombre d'années écoulées depuis le début de la simulation (sert à la croissance).
    years = (day - config.start).days / 365.25
    # Résultat final : facteur du jour de semaine x facteur du mois x croissance cumulée (1,04 puissance le nombre d'années).
    return weekday_factor * MONTH_FACTOR[day.month] * (1 + config.yearly_growth) ** years


# Générateur qui énumère les mois de "start" à "end" : (2023, 1), (2023, 2), ... C'est la boucle principale de generate.py.
def month_iter(start: date, end: date):
    year, month = start.year, start.month
    while date(year, month, 1) <= end:
        # On "rend" ce mois à l'appelant (yield = renvoyer une valeur puis reprendre plus tard au même endroit).
        yield year, month
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)


# Renvoie le dernier jour d'un mois. Sert aux dates de facturation (les factures sont émises en fin de mois).
def month_end(year: int, month: int) -> date:
    return (date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)) - timedelta(days=1)


# Énumère chaque jour d'un mois, borné par les dates de début et de fin de la simulation.
def days_of_month(year: int, month: int, config: Config):
    day = date(year, month, 1)
    while day.month == month and day <= config.end:
        if day >= config.start:
            yield day
        day += timedelta(days=1)
