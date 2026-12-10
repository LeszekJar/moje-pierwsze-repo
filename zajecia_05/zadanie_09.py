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

def srednia(wyniki):
    suma = 0
    for wynik in wyniki:
        suma += wynik
    return suma/len(wyniki)

def liczba_zaliczen(wyniki):
    for wynik in wyniki:
        if wynik > 50:
            zaliczenia.append(wynik)
    return zaliczenia

wyniki = []
zaliczenia = []
n = int(input())
for i in range(n):
   wynik = wczytaj_wynik()
   wyniki.append(wynik)

liczba_zaliczen(wyniki)

print(f"Wyniki: {wyniki}")
print(f"Średnia: {srednia(wyniki)}")
print(f"Liczba zaliczeń: {len(zaliczenia)}")