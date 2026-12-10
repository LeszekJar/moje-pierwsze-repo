imie1 = input("imię studenta 1: ")
punkty1 = int(input("pkt studenta 1: "))
if punkty1 <= 49:
    ocena1 = 2
elif punkty1 >= 50 and punkty1 <= 69:
    ocena1 = 3
elif punkty1 >= 70 and punkty1 <= 89:
    ocena1 = 4
elif punkty1 >= 90 and punkty1 <= 100:
    ocena1 = 5

imie2 = input("imię studenta 2: ")
punkty2 = int(input("pkt studenta 2: "))
if punkty2 <= 49:
    ocena2 = 2
elif punkty2 >= 50 and punkty2 <= 69:
    ocena2 = 3
elif punkty2 >= 70 and punkty2 <= 89:
    ocena2 = 4
elif punkty2 >= 90 and punkty2 <= 100:
    ocena2 = 5

imie3 = input("imię studenta 3: ")
punkty3 = int(input("pkt studenta 3: "))
if punkty3 <= 49:
    ocena3 = 2
elif punkty3 >= 50 and punkty3 <= 69:
    ocena3 = 3
elif punkty3 >= 70 and punkty3 <= 89:
    ocena3 = 4
elif punkty3 >= 90 and punkty3 <= 100:
    ocena3 = 5

print(f"{imie1}: {ocena1}")
print(f"{imie2}: {ocena2}")
print(f"{imie3}: {ocena3}")

#dużo kodu, masakra