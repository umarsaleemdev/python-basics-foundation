print("1. Check if a number is even or odd\n2. grade calculator\n3. Check if a person is eligible to vote")
num=int(input("Enter program number: "))
if num == 1:
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
elif num == 2:
    score = int(input("Enter your score: "))
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print("Your grade is:", grade)
elif num == 3:
    age = int(input("Enter your age: "))
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")
else:
    print("Invalid program number")        