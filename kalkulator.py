# podstawy programowania
#print("hello, world")
#imie = input("podaj swoje imię: ")
#print ("twoje imię to : ", imie)
def dodawanie(a, b):
    return a + b
def odejmowanie(a, b):
    return a - b
def mnozenie(a, b):
    return a * b
def dzielnie(a, b):
    if b != 0:
        return a/b
    else:
        return "nie można dzielić przez zero"
print("wybierz operacje: ")
print("1. dodawanie")
print("2. odejmowanie ")
print("3. mnożenie ")
print("4. dzielenie ")

wybor = input("wybierz opracje (1/2/3/4) : ")

if wybor in ("1, 2, 3, 4,"):
    num1 = float(input("podaj pierwszą liczbę : "))
    num2 = float(input("podaj drugą liczbę: "))
    
    if wybor == "1" :
        print("wynik: ", dodawanie(num1, num2))
    elif wybor == "2" :
        print("wynik: ", odejmowanie(num1, num2))
    elif wybor == "3" :
        print("wynik: ", mnozenie(num1, num2))
    elif wybor == "4" :
        print("wynik: ", dzielenie(num1, num2))
else:
    print("błędny wybór")            