# Lab 06 – Zadanie 2 (★): Usuwanie duplikatów
#
# Program wczytuje słowa oddzielone spacjami i wypisuje DOKŁADNIE
# (dla danych  a b a c b a):
#     Bez duplikatów: a b c                   <- kolejność pierwszych wystąpień
#     Usunięto: 3                             <- ile słów odrzucono
#     Unikalne (alfabetycznie): a b c         <- zbiór (set) posortowany
#
# Wskazówka: do pilnowania „czy już widziałem to słowo” użyj zbioru seen = set().
# Sprawdzanie  x in seen  w zbiorze jest dużo szybsze niż w liście.

# TODO: Twój kod poniżej

line = input()
words = line.split()

seen = set()
unique = []

for word in words:
    if word not in seen:
        seen.add(word)
        unique.append(word)

removed = len(words) - len(unique)

print(f"Bez duplikatów: {' '.join(unique)}")
print(f"Usunięto: {removed}")
print(f"Unikalne (alfabetycznie): {' '.join(sorted(seen))}")
