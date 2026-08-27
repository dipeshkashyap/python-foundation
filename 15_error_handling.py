from calculator import division
# Error Handling

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))
except ValueError:
    print("Enter a valid number")

try :
    print("Division: ", division(a, b))
except ZeroDivisionError:
    print("Can't Divide by Zero ")
    

try:
    age = int(input("Enter Your Age: "))
    print("You are", age,"old.")
except ValueError:
    print("Enter a valid number.")