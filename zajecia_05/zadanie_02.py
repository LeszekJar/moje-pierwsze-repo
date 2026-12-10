def ocena(punkty):
    if punkty < 55:
        return 2
    if punkty < 70:
        return 3
    if punkty < 90:
        return 4
    return 5

for i in range(3):
    imie = input("imię studenta: ")
    punkty = int(input("punkty: "))
    wynik = ocena(punkty)
    print(f"{imie}: {wynik}")
