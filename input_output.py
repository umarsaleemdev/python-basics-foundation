# program01
# profile generator
print("Menu:\n1. Profile Generator\n2. Simple Calculator")
num=int(input("Enter program number: "))
if num == 1:
    name = input("What is your name? ")
    age = int(input("What is your age? "))
    adress = input("What is your address? ")
    job = input("What is your job? ")
    print("Your profile:")
    print("Name:", name)
    print("Age:", age)
    print("Address:", adress)
    print("Job:", job)
elif num == 2:
    # program02
    # simple calculator
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Choose operation (+, -, *, /): ")
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"
    else:
        result = "Invalid operation"
    print("Result:", result)
else:
    print("Invalid program number")
