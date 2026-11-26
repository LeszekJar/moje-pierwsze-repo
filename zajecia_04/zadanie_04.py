n = int(input())
liczby = []
dodatnie = []

for i in range(2, n+2):
    liczby.append(int(input()))

for liczba in liczby:
    if liczba > 0:
        dodatnie.append(liczba)

print(f"Dodatnie: {dodatnie}")
print(f"Liczba dodatnich: {len(dodatnie)}")
