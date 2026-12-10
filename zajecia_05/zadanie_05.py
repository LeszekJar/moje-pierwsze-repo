def czy_parzysta(liczba):
    if liczba%2 == 0:
        return True
    else:
        return False

for i in range(2):
    liczba = int(input())
    if czy_parzysta(liczba) == True:
        print("Parzysta")
    else:
        print("Nieparzysta")