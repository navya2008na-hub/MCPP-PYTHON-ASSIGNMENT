def add(num1, num2):
    print(f"Addition of {num1} and {num2} is {num1 + num2}")

def subtract(num1, num2):
    print(f"Subtraction of {num1} and {num2} is {num1 - num2}")

def multiply(num1, num2):
    print(f"Multiplication of {num1} and {num2} is {num1 * num2}")

def divide(num1, num2):
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(f"Division of {num1} and {num2} is {num1 / num2}")

while True:
    print("\n--- SIMPLE CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Exiting the program")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == 1:
        add(num1, num2)
    elif choice == 2:
        subtract(num1, num2)
    elif choice == 3:
        multiply(num1, num2)
    elif choice == 4:
        divide(num1, num2)
    else:
        print(f"Invalid choice: {choice}")