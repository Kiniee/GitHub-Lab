def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b

def main():
    print("This is a simple adder program")
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        result = add_numbers(a, b)
        print("The sum is:", result)
    except ValueError:
        print("Invalid input! Please enter numeric values only.")

if __name__ == "__main__":
    main()
