
#kalkulator bmi
#wzór BMI=masa ciała / wzorst 2
def oblicz_bmi():
    print("--- Kalkulator BMI ---")
    
    try:
        waga = float(input("Podaj swoją wagę w kg : "))
        wzrost_cm = float(input("Podaj swój wzrost w cm : "))
        wzrost_m = wzrost_cm / 100
        bmi = waga / (wzrost_m ** 2)
        
        print(f"\nTwoje BMI wynosi: {bmi:.2f}")
        
        if bmi < 18.5:
            print("Kategoria: Niedowaga")
        elif 18.5 <= bmi < 25:
            print("Kategoria: Wartość prawidłowa")
        elif 25 <= bmi < 30:
            print("Kategoria: Nadwaga")
        else:
            print("Kategoria: Otyłość")
            
    except ValueError:
        print("Błąd: Proszę podać poprawne liczby.")

oblicz_bmi()