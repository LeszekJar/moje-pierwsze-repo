imie = input("Podaj imię: ")
pkt1 = int(input("Podaj liczbę punktów z pierwszej części sprawdzianu: "))
pkt2 = int(input("Podaj liczbę punktów z drugiej części sprawdzianu: "))

suma = pkt1 + pkt2
print("Student: ", imie)
print("Suma: ", suma)

if suma >= 15 and pkt1 >=5 and pkt2 >= 5:
    print("Zaliczone")

elif suma < 15 and pkt1 < 5 or pkt2 < 5:
    print("Niezaliczone")


