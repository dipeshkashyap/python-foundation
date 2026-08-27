name = "Dev"

def greet():
    message = "Hi"
    print(message,name)
  
greet()

print(name)
# print(message)

x = 10

def greet():
    X = 20
    print(x,X)
  
greet()

print(x)
print(X) # NameError: name 'X' is not defined. Did you mean: 'x'?