n = int(input())
suma = 0

if n > 0:
    for i in range(n):
        liczba = int(input())
        if liczba%4 == 0:
            suma += liczba
else:
    print("niepoprawna wartość")

print(suma)


