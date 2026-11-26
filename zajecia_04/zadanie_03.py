n = int(input())
liczby = []
suma = 0
for i in range(2, n+2):
    liczby.append(int(input()))

for liczba in liczby:
    suma = suma + liczba

srednia = suma / len(liczby)

print(f"Suma: {suma}")
print(f"Średnia: {srednia}")

