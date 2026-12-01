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
ruch = 0

ruch = 0

while True:

    for i in range(len(cards)):
        if revealed[i]:
            print(cards[i], end=" ")
        else:
            print("?", end=" ")
    print()

    line = input()
    parts = line.split()
    first = int(parts[0])
    second = int(parts[1])

    if first == second:
        print("Podaj dwie różne karty")

    else:
        ruch += 1

        if cards[first] == cards[second]:
            print("Para!")
            revealed[first] = True
            revealed[second] = True

        else:
            print("Pudło")