n = int(input())
liczby = []

for i in range(n):
    liczba = int(input())
    liczby.append(liczba)

największa = liczby[0]
indeksy = []
for i in range(len(liczby)):
    if liczby[i] > największa:
        największa = liczby[i]
    indeksy.append(i)

print("indeksy: ",indeksy)

ostatni = 0
for indeks in indeksy:
    if indeks > ostatni:
        ostatni = indeks


print(f"Największa: {największa}")
print(f"Indeks: {ostatni}")

