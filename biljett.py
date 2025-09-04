print("Hejsan, hur gammal är du?")
age = input()
age = int(age)

if age <= 14:
    print("En barnbiljett för dig kostar: 16kr")

elif age <= 20:
    print("Du ska ha en ungdomsbiljett för 20kr")

elif age <= 64:
    print("du ska ha en ordinarie biljett fööör 27kr")

elif age >= 65: 
    print("Du ska haen senior biljett för hela 21kr")

