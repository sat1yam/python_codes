print("This script is for calculator")
num1=int(input("Enter your first number: "))
num2=int(input("Enter you second number: "))

print("Enter you choice whatever you want to perform with above number: + - * /")
choice=input("Enter your choice: ")
if choice == '+':
    print("Addition of two number")
    print(num1 + num2)
elif choice == '-':
    print("Subtraction of two number")
    print(num1 - num2)
elif choice == '*':
    print("Multiplication of two number")
    print(num1 * num2)      
elif choice == '/':
    print("Division of two number")
    print(num1 / num2)
else:
    print("Invalid input")

