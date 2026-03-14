print("dom")
adres =input("w jakiej miejscowści ")
print("dom stoi w",adres,)
if adres=="kostrzyn":
  print("witaj ")
else:
   print("dane klienta")  
def __init__(klient, imie, wiek, płeć):
    klient.imie = imie
    klient.wiek = wiek
    klient.płeć = płeć
def przywitaj(klient):
    print("cześć ma na imię", klient.imie)