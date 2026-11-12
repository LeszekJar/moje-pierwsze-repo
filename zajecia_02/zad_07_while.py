n = int(input("Podaj nieujemną liczbę całkowitą: "))
wiersz = 0

if n  > 1:
    print("Python 0")
    while wiersz < n:
        wiersz = wiersz + 1
        print("Python ", 2**wiersz)

elif n == 1:
    print("Python 0")

elif n == 0:
    print ()
    
else:
    print("Błędne dane wejściowe!")

