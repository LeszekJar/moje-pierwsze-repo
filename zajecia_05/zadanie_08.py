def wczytaj_wynik():
    wynik = int(input())
    if wynik >= 0 and wynik <= 100:
        return wynik
    else:
        poprawny = False
        while poprawny == False:
            wynik = int(input("Niepoprawny wynik"))
            if wynik >= 0 and wynik <= 100:
                poprawny = True
                return wynik

wyniki = []
n = int(input())
for i in range(n):
   wynik = wczytaj_wynik()
   wyniki.append(wynik)

print(wyniki)