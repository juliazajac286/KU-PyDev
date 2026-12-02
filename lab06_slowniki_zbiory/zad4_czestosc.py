# Lab 06 – Zadanie 4 (★): Częstość słów
#
# Program wczytuje linię tekstu i liczy, ile razy wystąpiło każde słowo
# (słownik: słowo -> liczba). Wypisz słowa od NAJCZĘSTSZEGO, w formacie:
#     to: 3
#     jest: 2
#     co: 1
# Przy równej liczbie kolejność dowolna.
#
# Wskazówki:
#   - counts[word] = counts.get(word, 0) + 1
#   - sortowanie po wartości: sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
#     (lambda dokładnie poznasz w labie 07 – na razie potraktuj ją jak przepis)

# TODO: Twój kod poniżej

line = input()
words = line.split()

counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

sorted_counts = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)

for word, count in sorted_counts:
    print(f"{word}: {count}")
