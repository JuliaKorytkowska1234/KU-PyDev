# Lab 05 – Zadanie 2 (★): System rezerwacji miejsc
#
# Sala ma 5 rzędów i 8 miejsc w rzędzie (numeracja od 1).
# Miejsce to KROTKA (rząd, miejsce), np. (2, 5). Rezerwacje trzymaj na liście krotek.
#
# Polecenia:
#     rezerwuj R M  – "Zarezerwowano (R, M)"
#                     jeśli już zajęte: "Miejsce (R, M) jest zajęte"
#                     jeśli poza salą:  "Nie ma takiego miejsca"
#     anuluj R M    – usuwa rezerwację (albo "Brak takiej rezerwacji")
#     lista         – wypisuje POSORTOWANĄ listę rezerwacji, np. [(1, 1), (2, 5)]
#     wolne         – "Wolne miejsca: 38"
#     koniec
#
# Wskazówki:
#   - parts = line.split()  ->  ["rezerwuj", "2", "5"]
#   - seat = (int(parts[1]), int(parts[2]))
#   - print(sorted(reservations)) – krotki sortują się po kolei: najpierw rząd, potem miejsce

ROWS = 5
SEATS_PER_ROW = 8
reservations = []
Wskazówki:
#   - command, _, item = line.partition(" ")  dzieli linię na polecenie i resztę
#   - ", ".join(lista) skleja elementy listy w jeden tekst
# TODO: Twój kod poniżej

while True:
    line = input()
    command, _, item = line.partition(" ")
    if command == "koniec":
            break
    parts = item.split()
    seats = (int(parts[0]), int(parts[1]))

    if command == "rezerwuj":
        if seats not in reservations:
           if seat[0] < 1 or seat[0] > ROWS or seat[1] < 1 or seat[1] > SEATS_PER_ROW:
                print(f"Nie ma takiego miejsca")
           else:  reservations.append(seats)
        elif seats in reservations:
            print(f"Miejsce {seats} jest zajęte")    
        
    if command == "anuluj":
        if seats in reservations:
            reservations.remove(seats)
        else:
            print("Brak takiej rezerwacji")
    if command == "lista":
        print(sorted(reservations))
    if command == "wolna":
<<<<<<< HEAD
        print(f"Wolna miejsca: {ROWS * SEATS_PER_ROW - len(reservations)}")
=======
        print(f"Wolna miejsca: {ROWS * SEATS_PER_ROW - len(reservations)}")
    
>>>>>>> abefca9 (06_2)
