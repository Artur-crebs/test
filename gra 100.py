import random

def gra_w_zgadywanie_liczby():
    wylosowana_liczba = random.randint(1, 100)
    liczba_prob = 0
    limit_prob = 10

    print("Witaj w grze w zgadywanie liczby!")

    while liczba_prob < limit_prob:
        try:
            zgadnij = int(input("Podaj liczbę (od 1 do 100): "))

            if zgadnij < 1 or zgadnij > 100:
                print("Podana liczba jest poza zakresem.")
                continue

            liczba_prob += 1

            if zgadnij < wylosowana_liczba:
                print("Za mała liczba. Spróbuj jeszcze raz.")
            elif zgadnij > wylosowana_liczba:
                print("Za duża liczba. Spróbuj jeszcze raz.")
            else:
                print(f"Gratulacje! Odgadłeś liczbę {wylosowana_liczba} w {liczba_prob} próbach.")
                break

        except ValueError:
            print("To nie jest liczba. Spróbuj jeszcze raz.")
    else:
        print(f"Przegrałeś. Wylosowana liczba to {wylosowana_liczba}.")

    nowa_gra = input("Chcesz zagrać jeszcze raz? (tak/nie): ").lower()
    if nowa_gra == "tak":
        gra_w_zgadywanie_liczby()
    else:
        print("Dziękuję za grę!")

gra_w_zgadywanie_liczby()