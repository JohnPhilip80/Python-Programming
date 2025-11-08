name = input("Enter your name: ")
print("Hello " + name + "!")
age = int(input("Enter your age: "))
print("You will be " , age + 1 , " years old next year")
price = float(input("Enter your price: "))
discount = price * 0.1
print("Discount: ", discount)

answer = input("Are you Student? yes or no: ")
is_student = answer == "yes"
if is_student:
    print("Welcome student")
else:
    print("Welcome Guest")