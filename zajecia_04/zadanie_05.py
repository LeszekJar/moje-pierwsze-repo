n = int(input())
liczby = []

for i in range(2, n+2):
    liczby.append(int(input()))

największa = liczby[0]

for liczba in liczby:
    if liczba > największa:
        największa = liczba

print(f"Najwięszka: {największa}")


