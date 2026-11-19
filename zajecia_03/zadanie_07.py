n = int(input("Liczba studentów: "))

suma = 0


for i in range(n):
    punkty = int(input(f"Podaj punkty studenta nr.{i}: "))

    iteracja = i
    poprawny_wynik = True
    while iteracja == i:
        if punkty >= 0 and punkty <= 100:
            suma = suma+punkty
            iteracja = iteracja + 1
        else:
            poprawny_wynik = False
            while poprawny_wynik == False:
                punkty = int(input("Błędny wynik. Podaj ilość punktów jeszcze raz: "))
                if punkty >= 0 and punkty <= 100:
                    poprawny_wynik = True


        

print("Suma: ", suma)

        