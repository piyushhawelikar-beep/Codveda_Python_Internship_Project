def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

if __name__ == "__main__":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    choice = input("Choose (+, -, *, /): ")

    if choice == "+":
        print("Result:", add(a, b))
    elif choice == "-":
        print("Result:", subtract(a, b))
    elif choice == "*":
        print("Result:", multiply(a, b))
    elif choice == "/":
        print("Result:", divide(a, b))
    else:
        print("Invalid choice")
