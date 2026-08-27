from calculator import add, subtract, division, multiply, power, modulo, floor_divide, average
import math

# Name Input
name = input("What is your name? ")

def greet(name):
    print("Hello", name)
greet(name)

# Number Input
a = float(input("Enter First Number: "))
b = float(input("Enter Second Number: "))

print("Addition: ", add(a, b))
print("Subtraction: ", subtract(a, b))
print("Multiplication: ", multiply(a, b))
print("Division: ", division(a, b))
print("Power: ", power(a, b))
print("Modulo: ", modulo(a, b))
print("Floor Divide:", floor_divide(a, b))
print("Average: ", average(a, b))
print("Square Root: ", math.sqrt(a))
print("Square Root: ", math.sqrt(b))
print("Floor: ", math.floor(a))
print("Floor: ", math.floor(b))
print("ceil: ", math.ceil(a))
print("ceil: ", math.ceil(b))
print("power: ", math.pow(a, b))