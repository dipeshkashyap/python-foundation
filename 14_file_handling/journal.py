
import datetime

info = input("What did you learn today? ")
now = str(datetime.datetime.now())
print(now, "-", info)

with open("data.txt", "a") as file:
    file.write(now + "-" + info + "\n")
  
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
  
# with open("data.txt", "w") as file:
#     file.write(info)