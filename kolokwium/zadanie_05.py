n = int(input())
wyniki = []
poprawny = True
for i in range(n):
    wynik = int(input())
    if wynik >= 0 and wynik <= 100:
        wyniki.append(wynik)
    else:
        poprawny = False
        while poprawny == False:
            print("Niepoprawny wynik")
            wynik = int(input())
            if wynik >= 0 and wynik <= 100:
                    wyniki.append(wynik)
                    poprawny = True


p = int(input("próg"))

lw = 0
suma = 0
for el in wyniki:
    if el >= p:
        suma += el
        lw += 1

print(f"Wyniki: {wyniki}")
print(f"Co najmniej próg: {lw}")
print(f"Suma wyników: {suma}")
