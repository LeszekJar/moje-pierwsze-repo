n = int(input("Podaj nieujemną liczbę całkowitą: "))


if n  > 1:
    print("Python 0")
    for i in range(n-1):
        print("Python ", (2**(i+1)))
elif n == 1:
    print("Python 0")

elif n == 0:
    print ()
    
else:
    print("Błędne dane wejściowe!")





