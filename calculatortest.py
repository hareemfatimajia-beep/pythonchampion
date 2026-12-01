def title():
    print("====CALCULATOR====")

def calc(a ,b, op):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b

title()

try:
    x = int(input("Enter the first number"))
    y = int(input("Enter the second number"))
    op = input("enter a operation (+ ,-,*,/)")
    print(calc (x,y,op))
except ValueError:
    print("numbers only!!!!!!!!!!!!!!!!!!!!")
except ZeroDivisionError:
    print("Division by 0 is not possible")

