
import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def square_root(a):
    if a < 0:
        return "Cannot find square root of negative number"
    return math.sqrt(a)

def modulus(a, b):
    if b == 0:
        return "Cannot perform modulus by zero"
    return a % b


print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Square Root")
print("6. Modulus")

choice = int(input("Enter your choice: "))

if choice == 5:
    a = float(input("Enter a number: "))
    print("Result:", square_root(a))

elif choice in [1, 2, 3, 4, 6]:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == 1:
        print("Result:", add(a, b))
    elif choice == 2:
        print("Result:", subtract(a, b))
    elif choice == 3:
        print("Result:", multiply(a, b))
    elif choice == 4:
        print("Result:", divide(a, b))
    elif choice == 6:
        print("Result:", modulus(a, b))

else:
    print("Invalid choice")
