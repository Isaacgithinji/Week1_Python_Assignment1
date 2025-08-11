def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def get_operation(prompt):
    valid = ["+", "-", "*", "/"]
    while True:
        op = input(prompt).strip()
        if op in valid:
            return op
        print("Invalid operation. Choose one of: +, -, *, /")

def main():
    a = get_number("Enter the first number: ")
    b = get_number("Enter the second number: ")
    op = get_operation("Enter an operation (+, -, *, /): ")

    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    else:  # division
        if b == 0:
            print("Error: Division by zero is not allowed.")
            return
        res = a / b

    print(f"{a} {op} {b} = {res}")

if __name__ == "__main__":
    main()
