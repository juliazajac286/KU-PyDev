
"""Lab 07 – Zadanie 3 (★): Analiza danych z pliku CSV.

Plik dane/oceny.csv ma nagłówek: imie,nazwisko,ocena
Ocena studenta to krotka ("Imię Nazwisko", ocena_float).
"""
import csv


def load_grades(path):
    """Wczytuje plik CSV i zwraca listę krotek."""
    grades = []

    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            name = row["imie"] + " " + row["nazwisko"]
            grade = float(row["ocena"])
            grades.append((name, grade))

    return grades


def average(grades):
    """Średnia ocen; dla pustej listy zwraca 0.0."""
    if not grades:
        return 0.0

    total = 0

    for name, grade in grades:
        total += grade

    return total / len(grades)


def best(grades):
    """Zwraca studenta z najwyższą oceną."""
    if not grades:
        return None

    best_student = grades[0]

    for student in grades:
        if student[1] > best_student[1]:
            best_student = student

    return best_student


def count_passing(grades, threshold=3.0):
    """Liczy studentów z oceną >= threshold."""
    count = 0

    for name, grade in grades:
        if grade >= threshold:
            count += 1

    return count


def main():
    grades = load_grades("dane/oceny.csv")
    print(f"Liczba studentów: {len(grades)}")
    print(f"Średnia: {average(grades):.2f}")
    print(f"Najlepszy wynik: {best(grades)}")
    print(f"Zaliczyło: {count_passing(grades)}")


if __name__ == "__main__":
    main()
