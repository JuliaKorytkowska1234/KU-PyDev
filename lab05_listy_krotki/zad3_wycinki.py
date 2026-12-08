# Lab 05 – Zadanie 3 (★): Wycinki (slicing) i metody list
#
# Program wczytuje w jednej linii liczby całkowite oddzielone spacjami
# i wypisuje DOKŁADNIE (dla danych  5 3 8 1 9 2):
#     Pierwsze 3: [5, 3, 8]
#     Ostatnie 3: [1, 9, 2]
#     Co drugi: [5, 8, 9]
#     Odwrócona: [2, 9, 1, 8, 3, 5]
#     Posortowana: [1, 2, 3, 5, 8, 9]
#     Min: 1, max: 9, suma: 28
#
# Używaj wycinków: lista[a:b], lista[-3:], lista[::2], lista[::-1]
# oraz funkcji sorted(), min(), max(), sum().
# Wskazówka: [int(x) for x in ...] poznasz później – na razie zbuduj listę pętlą for.

# TODO: Twój kod poniżej
<<<<<<< HEAD

line = input()
numbers = []
=======
line = input()
numbers = []
pierwsze = []
ostatnie = []
co_drugi = []
posortowane = []
>>>>>>> abefca9 (06_2)

for x in line.split():
    numbers.append(int(x))

<<<<<<< HEAD
pierwsze = numbers[:3]
ostatnie = numbers[-3:]
co_drugi = numbers[::2]
odwrocone = numbers[::-1]
posortowane = sorted(numbers)

maksi = max(numbers)
mani = min(numbers)
suma = sum(numbers)

print(f"Pierwsze 3: {pierwsze}")
print(f"Ostatnie 3: {ostatnie}")
print(f"Co drugi: {co_drugi}")
print(f"Odwrócona: {odwrocone}")
print(f"Posortowana: {posortowane}")
print(f"Min: {mani}, max: {maksi}, suma: {suma}")
=======


pierwsze = numbers[:3]
ostatnie = numbers[-3 :]
co_durgi = numbers[::2]
odwrococone = numbers [::-1]
posortowane = sorted(numbers)
maksi = max(numbers)
mani = min(numbers)
suma  = sum(numbers)

print(f"Pierwsa 3: {pierwsze}")
print(f"Ostatnie 3: {ostatnie}")
print(f"Co drugi: {co_drugi}") 
print(f"Odwrócona: {odwrocone}")
print(f"Posortowana: {posortowane}")
print(f"Min: {mani}, max: {maksi}, suma: {suma  }")
>>>>>>> abefca9 (06_2)
