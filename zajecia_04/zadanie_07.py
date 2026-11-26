n = int(input())
liczby = []
for i in range(2, n+2):
    liczby.append(int(input()))

szukana = int(input())
wystapienie = False

for liczba in range(len(liczby)):           #Nie działa, do poprawienia
    wypisane = False
    while wypisane == False:
        if liczba == szukana:
            print(f"Indeks: {liczby[liczba]}")
            wypisane = True
            wystapienie = True
        else:
            wypisane = False
            break
    
if wystapienie == False:
    print("Nie znaleziono")

