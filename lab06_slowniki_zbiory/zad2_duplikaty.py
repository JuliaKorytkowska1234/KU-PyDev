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
seen = set()
delate = 0
unikalne = []
while True:
    words = input("Podaj slowa").split()
    if not words:
        break

    for i in range(len(words)):
        if words[i] not in seen:
            seen.add(words[i])
            unikalne.append(words[i])
        else:
            delate += 1

print(f"Bez duplikatów: {" ".join(unikalne)}")
print(f"Usunięto: {delate}")
print(f"Unikalne (alfabetycznie): {" ".join(sorted(unikalne))}")
