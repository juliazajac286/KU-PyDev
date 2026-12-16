
"""Lab 07 – Zadanie 2 (★): Funkcje przetwarzające napisy."""

VOWELS = "aąeęioóuy"


def normalize_spaces(text):
    """Usuwa spacje z brzegów i zamienia wielokrotne białe znaki na jedną spację."""
    return " ".join(text.split())


def normalize_name(text):
    """Porządkuje imię i nazwisko."""
    return normalize_spaces(text).title()


def is_palindrome(text):
    """Sprawdza, czy tekst jest palindromem."""
    cleaned = ""

    for char in text.lower():
        if char.isalpha():
            cleaned += char

    return cleaned == cleaned[::-1]


def count_vowels(text):
    """Liczy samogłoski, także polskie."""
    count = 0

    for char in text.lower():
        if char in VOWELS:
            count += 1

    return count
