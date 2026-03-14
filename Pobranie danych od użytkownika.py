# Pobranie danych od użytkownika
wejscie = input("Wpisz oceny oddzielone spacją: ")
oceny = [float(x) for x in wejscie.split()]

if not oceny:
    print("Lista jest pusta!")
else:
    # Min i Max
    minimum = oceny[0]
    maximum = oceny[0]
    suma = 0
    
    for ocena in oceny:
        if ocena < minimum:
            minimum = ocena
        if ocena > maximum:
            maximum = ocena
        suma += ocena

    # Średnia
    srednia = suma / len(oceny)

    # Mediana (wymaga posortowania)
    posortowane = sorted(oceny)
    n = len(posortowane)
    if n % 2 == 1:
        mediana = posortowane[n // 2]
    else:
        mediana = (posortowane[n // 2 - 1] + posortowane[n // 2]) / 2

    # Oceny powyżej średniej
    powyzej_sredniej = 0
    for ocena in oceny:
        if ocena > srednia:
            powyzej_sredniej += 1

    # Słownik wyników
    wyniki = {
        "srednia": srednia,
        "mediana": mediana,
        "min": minimum,
        "max": maximum,
        "powyzej_sredniej": powyzej_sredniej
    }

    print(wyniki)
       
        
        