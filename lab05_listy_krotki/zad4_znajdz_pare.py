# Lab 05 – Zadanie 4 (☆, dodatkowe): Gra „znajdź parę” (memory)
#
# Na stole leży 8 zakrytych kart (pozycje 0–7), po dwie z każdej litery.
# Gracz podaje dwie pozycje oddzielone spacją, np.  0 4
#   - jeśli karty są takie same: "Para!"  (karty zostają odkryte)
#   - jeśli różne: "Pudło"
#   - jeśli podał dwa razy tę samą pozycję: "Podaj dwie różne karty" (ruch się nie liczy)
# Po odkryciu wszystkich par: "Koniec gry w 5 ruchach"
#
# Przed każdym ruchem wypisz stół, np.:  ? ? A ? ? ? A ?
#
# Testy ustawiają BEZ_TASOWANIA, żeby układ kart był znany:

import os
import random

cards = ["A", "B", "C", "D", "A", "B", "C", "D"]
if "BEZ_TASOWANIA" not in os.environ:
    random.shuffle(cards)
revealed = [False] * len(cards)

# TODO: Twój kod poniżej

ruchy = 0

while not all(revealed):
    stol = []

    for i in range(len(cards)):
        if revealed[i]:
            stol.append(cards[i])
        else:
            stol.append("?")

    print(" ".join(stol))

    parts = input().split()
    pierwsza = int(parts[0])
    druga = int(parts[1])

    if pierwsza == druga:
        print("Podaj dwie różne karty")
        continue

    if cards[pierwsza] == cards[druga]:
        print("Para!")
        revealed[pierwsza] = True
        revealed[druga] = True
    else:
        print("Pudło")

    ruchy += 1

print(f"Koniec gry w {ruchy} ruchach")
