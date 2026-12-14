import os

username = input("Enter your username: ")
age = int(input("Enter your age = "))

# f = open(f'{username}.txt','a')
f = open(os.path.join(os.path.dirname(__file__), f"{username}.txt"), "a")
f.write(f"The username is {username}\nThe age is {age}")
f.close()
