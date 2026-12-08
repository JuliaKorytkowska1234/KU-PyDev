# Lab 05 – Zadanie 1 (★): Lista zakupów
#
# Program w pętli wczytuje polecenia (każde w osobnej linii):
#     dodaj <produkt>   – dopisuje produkt na koniec listy (append)
#     usuń <produkt>    – usuwa produkt (remove); jeśli go nie ma:
#                         "Nie ma takiego produktu"
#     sortuj            – sortuje listę alfabetycznie (sort)
#     pokaż             – wypisuje produkty po przecinku, np.  masło, mleko
#                         albo "Lista jest pusta"
#     koniec            – kończy program
#
# Wskazówki:
#   - command, _, item = line.partition(" ")  dzieli linię na polecenie i resztę
#   - ", ".join(lista) skleja elementy listy w jeden tekst

shopping = []

# TODO: Twój kod poniżej

<<<<<<< HEAD
=======

>>>>>>> abefca9 (06_2)
while True:
    line = input()

    if line == "koniec":
        break

    else:
        command, _, item = line.partition(" ")
        if command == "dodaj":
            shopping.append(item)
        if command == "usuń":
            if item in shopping:
                shopping.remove(item)
            else:
                print("Nie ma takiego produktu")
        if command == "sortuj":
            shopping.sort()
        if command == "pokaż":
            if shopping:
                print(print(", ".join(shopping)))
            else:
                print("Lista jest pusta")