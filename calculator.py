def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        print("Cannot divide by zero!")
    else:
        print("Result:", a / b)


def modulus(a, b):
    if b == 0:
        print("Cannot find modulus with zero!")
    else:
        print("Result:", a % b)


def power(a, b):
    return a ** b


def calculator():

    print("================================")
    print("       SIMPLE CALCULATOR")
    print("================================")

    while True:

        print("\nSelect an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 7:
                print("Thank you for using calculator!")
                break

            if choice < 1 or choice > 7:
                print("Invalid choice! Try again.")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == 1:
                result = addition(num1, num2)
                print("Result:", result)

            elif choice == 2:
                result = subtraction(num1, num2)
                print("Result:", result)

            elif choice == 3:
                result = multiplication(num1, num2)
                print("Result:", result)

            elif choice == 4:
                division(num1, num2)

            elif choice == 5:
                modulus(num1, num2)

            elif choice == 6:
                result = power(num1, num2)
                print("Result:", result)

        except ValueError:
            print("Please enter numbers only!")

        


calculator()