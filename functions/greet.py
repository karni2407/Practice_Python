def greet(a):
    return f"Hello {a} , Nice To Meet You!"

name = input("Enter your name : ")
name = name.capitalize()
print(greet(name))