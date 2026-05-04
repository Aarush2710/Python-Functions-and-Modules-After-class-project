print("Hello sir/mam")
print("This is your shopping list")
print("1:Redimi Buds 5c Earbuds")
print("2:Phone cover")
num1=int(input("1,2 Which one?  "))
if num1 == 1:
    print("Ok")
    print("price=5000")
    num2=str(input("Do you what it yes or no "))
    if num2=="yes":
        print("Ok plese do the pay on the counter")
    if num2 == "no":
        print("Ok no problem")
elif num1 == 2:
    print("Ok")
    print("price=100")
    num2=str(input("Do you what it yes or no "))
    if num2=="yes":
        print("Ok plese do the pay on the counter")
    if num2 == "no":
        print("Ok no problem")
    else:
        pass
