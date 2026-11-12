n = int(input("Podaj nieujemną liczbę całkowitą: "))
wiersz = 0

for i in range(n):
    wiersz = wiersz + 1
    if wiersz == 0:
        print()
    elif wiersz == 1:
        wiersz = wiersz - 1
    print (f"Python {2**wiersz}")


