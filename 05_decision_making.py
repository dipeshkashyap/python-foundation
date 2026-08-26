

name = input("What is your name? ")
print("Hello!", name)
age = int(input("What is your age? "))

if age < 13:
    print("You are child.", name)
  
elif age <= 17:
    print("You are a teenager.", name)
elif age <= 59:
    print("You are an adult.","Mr.", name)
elif age <= 100:
    print("You are a senior.","Mr.", name)
else:
    print("You are an Alien.","Mr", name)

print("Alright, Let's Play a game")

num = int(input("Choose a number: "))

if num < 0:
    print("Mr.", name,"You choose a negative number.")
elif num == 0:
    print("Mr.", name, "You choose a ZERO")
elif num > 0:
    print("Mr.", name, "You choose a positive number")
else:
    print("Choose a Number", name)