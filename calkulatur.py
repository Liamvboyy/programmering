def addition(x, y):
    return x + y

def subraction(x, y):
    return x - y

def multiplication(x, y):
    return x * y

def division(x, y):
    return x / y


print("Först Numbeir")

number_1 = input()
number_1 = int(number_1)

print("sekond")

number_2 = input()
number_2 = int(number_2)

print("what you do with numbers")
print("1 addition, 2 subtraction, 3 multiplication, 4 division?")

answer = input()
if answer == "1":
    result = addition(number_1, number_2)
    print(result)

elif answer == "2":
    result = subraction(number_1, number_2)
    print(result)

elif answer == "3":
    result = multiplication(number_1, number_2)
    print(result)

elif answer == "4":
    result = division(number_1, number_2)
    print(result)

