def dodatnie(liczby):
    for liczba in liczby:
        if liczba > 0:
            dod.append(liczba)
    return dod

dod = []
liczby = []
n = int(input())
for i in range(n):
    liczba = int(input())
    liczby.append(liczba)

dodatnie(liczby)

print(f"Oryginalna: {liczby}")
print(f"Dodatnie: {dod}")

