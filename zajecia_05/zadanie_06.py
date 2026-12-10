def suma_liczb(liczby):
    suma = 0
    for liczba in liczby:
        suma += liczba
    print(suma)

liczby = []
n = int(input())
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)

suma_liczb(liczby)

