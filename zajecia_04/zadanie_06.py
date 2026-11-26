n = int(input())
wyniki = []
poprawny_wynik = True
suma = 0

for i in range(2, n+2):
    punkty = int(input())
    if punkty >= 0 and punkty <= 100:
        poprawny_wynik = True
        wyniki.append(punkty)
    else:
        poprawny_wynik = False
        while poprawny_wynik == False:
            print("Niepoprawny wynik")
            punkty = int(input())
            if punkty >= 0 and punkty <= 100:
                poprawny_wynik = True
                wyniki.append(punkty)

zaliczenia = []            
for wynik in wyniki:
    if wynik > 50:
        zaliczenia.append(wynik)

for wynik in wyniki:
    suma = wynik + suma

srednia = suma/len(wyniki)

print(f"Wyniki: {wyniki}")
print(f"Średnia: {srednia}")
print(f"Liczba zaliczeń: {len(zaliczenia)}")


        

