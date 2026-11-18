# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej

while True:
    command = input().split()
    if command[0] == "dodaj":
        name = command[1]
        nr = command[2]
        contacts[name] = nr
        print(f"Zapisano {name}")
    elif command[0] == "szukaj":
        name  = command[1]
        contact = contacts.get(name)
        if contact:
            print(contacts[name])
        else:
            print("Brak kontaktu")
    elif command[0] == "usuń":
        name = command[1]
        if name in contacts:
            del contacts[name]
        else:
            print("Brak kontaktu")

    elif command[0] == "lista":
        contact_sorted = sorted(contacts.items())
        for name, nr in contacts_sorted:
            print(f"{name}: {nr}")
    
    else:
<<<<<<< HEAD
        break
=======
        break
>>>>>>> a79c652 (6zad_1)
