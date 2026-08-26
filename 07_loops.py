
# Loops

num = int(input("Enter a number: "))

print("Forward: ")
for i in range(num):
    print(i + 1)

print("Backward: ")

while num >= 1:
    print(num)
    num -= 1

num1 = int(input("Enter another number: "))

print("Even only: ")

for i in range(2, num1 + 1, 2):
    print(i + 0)


while num1 >= 1:
    print(num1)
    num1 -= 2