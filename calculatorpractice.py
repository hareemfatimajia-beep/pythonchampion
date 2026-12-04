def title():
    print("==== CALCULATOR ====")

def calc(a, b, op):
    if op == "+": return a + b
    elif op == "-": return a - b
    elif op == "*": return a * b
    elif op == "/": return a / b
    elif op == "%": return a % b
    elif op == "**": return a ** b
    else: return "Invalid operator!"

title()

try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    op = input("Enter an operation (+, -, *, /, %, **): ")
    print("Result:", calc(a, b, op))
except ValueError:
    print("Numbers only!")
except ZeroDivisionError:
    print("Division by 0 is not possible!")