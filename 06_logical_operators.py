

print("Hello, I'm HR from Google.")
print("I ask you few questions.")
print("To check your eligibility.")

name = input("What is your name? ")
age = int(input("Tell me your age. "))

print("Choose your current Python level: ")
print(1)
print(2)
print(3)
print(4)
print(5)
skill = int(input("What is your python skill level? "))

if age >= 18 and skill >= 3:
    print("eligible for a junior Python opportunity.")
    
elif age >=18 and skill < 3:
    print("you have to build projects")
  
print("Choose Yes or No")
projects = input("Do you have any projects? ")

if skill <= 3 or projects == "Yes":
    print("You are recommend applying for internships/junior opportunities.")
elif skill >= 1 or age <=17 or projects == "No":
    print("You are totally ineligible.")
else:
    print("recommend continuing to learn and build projects.")