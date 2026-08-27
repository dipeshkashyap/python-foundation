numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

square = []

for number in numbers:
    square.append(number ** 2)

print("Squares: ", square)

squares = [number ** 2 for number in numbers]
print("Squares: ", squares)
even = [number for number in numbers if number % 2 == 0]
print("Even Number: ", even)
greater = [number for number in numbers if number > 5]
print("Greater than 5: ", greater)

names = ["dipesh", "gaurav", "riya"]

uppercase = [name.upper() for name in names]
print("Uppercase", uppercase)