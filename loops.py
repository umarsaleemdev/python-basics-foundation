print("enter 1 to print numbers from 1 to 10 \nenter 2 to print multiplication table of a number \nenter 3 to print numbers from 10 to 1 \nenter 4 to guess the number")
choice=int(input("Enter your choice: "))
if choice == 1:
    for i in range(1, 11):
        print(i)
elif choice == 2:
    num=int(input("Enter a number: "))
    for i in range(1, 11):
        print(num, "x", i, "=", num*i)
elif choice == 3:
    for i in range(10, 0, -1):
        print(i)
elif choice == 4:
    numb=7
    while True:
        inp=int(input("Enter a number: "))
        if inp == numb:
            print("Correct!")
            break
else:    print("Invalid choice")