
# Text Analyzer

print("Which programming language named on a snake? ")
print("Rust")
print("Python")

data = input("Which one is correct? ")

print(data.strip())
print(data.upper())
print(data.lower())
print(len(data))
print(data[0])
print(data[4])
print(data[0:6])
print(data[:-1])
print(data[2])
print(data[3])
print(data[-4])
print(data[0: ])
print(data[ : ])

if data.lower() == "Python":
    print("you are Right.")
else:
    print("Oops! Worng.")