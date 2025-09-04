print ("hej! Hur gammal är du?") 
age = input()
age = int(age)

if age < 18:
    print("Du är ett barn")

elif age >= 18 and age < 60:
    print("Du är en unc")

elif age >= 60:
    print("Du är gamling") 

else:
    print("jag vet inte vad du är")

if age == 13:
    print("Du är otursnummret.")