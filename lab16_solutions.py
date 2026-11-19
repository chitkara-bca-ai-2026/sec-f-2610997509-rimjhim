def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(base, exponent=2):
    return base ** exponent

def format_number(number):
    if isinstance(number, float) and number.is_integer():
        return str(int(number))
    return str(number)

def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Enter a valid number.")

def display_menu():
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("0. Exit")

def show_history(history):
    if len(history) == 0:
        print("No calculation history available.")
    else:
        print("\n--- Calculation History ---")
        for index, record in enumerate(history, start=1):
            print(f"{index}. {record}")

def calculate(choice, a, b):
    if choice == 1:
        result = add(a, b)
        symbol = "+"
    elif choice == 2:
        result = subtract(a, b)
        symbol = "-"
    elif choice == 3:
        result = multiply(a, b)
        symbol = "*"
    elif choice == 4:
        result = divide(a, b)
        symbol = "/"
    elif choice == 5:
        result = modulus(a, b)
        symbol = "%"
    elif choice == 6:
        exponent = 2 if b == 0 else b
        result = power(a, exponent)
        symbol = f"** {format_number(exponent)}"
        if b == 0:
            print("Default exponent selected: 2")
    else:
        return None, None

    if result is None:
        print("Error: Division or modulus by zero is not allowed.")
        return None, None

    expression = (
        f"{format_number(a)} {symbol} {format_number(b)}"
        if choice != 6
        else f"{format_number(a)} ** {format_number(exponent)}"
    )
    return result, expression

def main():
    history = []

    print("=" * 50)
    print("   ENTERPRISE MODULAR UTILITY CALCULATOR")
    print("=" * 50)

    while True:
        display_menu()

        try:
            choice = int(input("\nEnter your choice (0-7): "))
        except ValueError:
            print("Invalid choice! Please enter an integer.")
            continue

        if choice == 0:
            print("Exiting calculator. Goodbye!")
            break

        if choice == 7:
            show_history(history)
            continue

        if choice not in range(1, 7):
            print("Invalid choice! Please select 0-7.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result, expression = calculate(choice, a, b)

            if result is not None:
                output = (
                    f"{expression} = {format_number(result)}"
                )
                print(f"[RESULT] {output}")
                history.append(output)

        except (OverflowError, ValueError):
            print("Error: Result is too large or invalid.")

if __name__ == "__main__":
    main()
