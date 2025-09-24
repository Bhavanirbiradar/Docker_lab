def calculator():
    print("Simple Arithmetic Calculator")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Select operation:\n1. Add\n2. Subtract\n3. Multiply\n4. Divide")
    choice = input("Enter choice (1/2/3/4): ")

    if choice == '1':
        print(f"Result: {a + b}")
    elif choice == '2':
        print(f"Result: {a - b}")
    elif choice == '3':
        print(f"Result: {a * b}")
    elif choice == '4':
        if b != 0:
            print(f"Result: {a / b}")
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    calculator()

