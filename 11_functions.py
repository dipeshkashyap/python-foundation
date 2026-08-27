
name = input("Enter your name: ")

def greet(name):
    print("Hello", name,"!")
greet(name)

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def division(a, b):
    return a / b
def power(a, b):
    return a ** b
def floor_divide(a, b):
    return a // b
def modulo(a, b):
    return a % b
def average(a, b):
    return (a + b)/2
  
print(add(a, b))
print(subtract(a, b))
print(multiply(a, b))
print(division(a, b))
print(power(a, b))
print(floor_divide(a, b))
print(modulo(a, b))
print(average(a, b))
