
"""Lab 09 – Zadanie 2 (★): Suma liczb z pliku tekstowego."""


def sum_numbers(path):
    """Sumuje liczby z pliku i zwraca (suma, liczba_pominiętych)."""
    total = 0.0
    skipped = 0

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                value = float(line)
                total += value
            except ValueError:
                skipped += 1

    return total, skipped
