glass = 20
varmkorv = 15
läsk = 15
godis = 10

print("Vad vill du ha din dumming?")

answer = input()
antal = int(input("Hur många vill du ha?"))

pris = 0

if answer == "glass": 
    pris = 20

if answer == "läsk": 
    pris = 15

if answer == "godis": 
    pris = 10

if answer == "varmkorv": 
    pris = 15

total = pris * antal

if pris > 0:
    print("dethär kommer att kosta", total, "kr")
else:
    print("Det finns inte här din dumming")

    



    



