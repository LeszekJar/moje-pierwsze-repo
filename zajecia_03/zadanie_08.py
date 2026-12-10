n = int(input("liczb całkowita: "))

odpowiedz = -1
poprawna = True
proby = 0
rozwiazania = 0

for i in range (1, n+1):
    while proby < 3:
        print(f"Podaj kwadrat liczby {i}: ")
        odpowiedz = int(input())

        if odpowiedz == i**2:
            print("Poprawna odpowiedź")
            poprawna = True
            proby = 0
            rozwiazania = rozwiazania + 1
            break
        else:
            print("Błedna odpowiedź")
            poprawna = False
            proby = proby + 1


print("Poprawnie rozwiązane: ", rozwiazania)
