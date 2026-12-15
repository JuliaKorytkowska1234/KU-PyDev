"""Lab 09 – Zadanie 2 (★): Suma liczb z pliku tekstowego."""


def sum_numbers(path):
    """Sumuje liczby zapisane po jednej w linii.

    Puste linie pomija bez liczenia. Linie, których nie da się zamienić na float
    (np. "abc", "4,5"), pomija i LICZY jako pominięte.
    Zwraca krotkę (suma, liczba_pominiętych), np. (9.5, 2).

    Wskazówka:
        try:
            value = float(line)
        except ValueError:
            skipped += 1
    """
    total_sum = 0.0
    skipped_count = 0       
    for line in open(path, "r", encoding="utf-8"):
        line = line.strip()
        if not line:
            continue  # Pomijamy puste linie
        try:
            value = float(line)
            total_sum += value
        except ValueError:
            skipped_count += 1  # Liczymy pominięte linie
    return total_sum, skipped_count
