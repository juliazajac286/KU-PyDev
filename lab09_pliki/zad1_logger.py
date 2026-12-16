
"""Lab 09 – Zadanie 1 (★): Logowanie zdarzeń do pliku.

Każdy wpis to jedna linia:  2026-12-08 09:15:02 | treść komunikatu
"""
from datetime import datetime


def log(message, path):
    """Dopisuje na KOŃCU pliku linię z datą i komunikatem."""
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{date} | {message}\n")


def read_log(path):
    """Zwraca listę wpisów. Brak pliku -> pusta lista."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.rstrip("\n") for line in f]
    except FileNotFoundError:
        return []


def count_entries(path):
    """Zwraca liczbę wpisów w logu."""
    return len(read_log(path))
