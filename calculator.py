def calculate(a, b, op):
    if op == "+":
        return a +
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid operator"

while True:
    a = float(input("Enter first number: "))
    op = input("Operator (+ - * /): ")
    b = float(input("Enter second number: "))

    print("Result:", calculate(a, b, op))

    cont = input("Continue? (y/n): ")
    if cont.lower() != "y":
        break