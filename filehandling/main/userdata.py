import os

def user_details():
    username = input("Enter your username: ")
    return username


def create_file(u):
    filename = u + ".txt"
    print("Would you like to add text to your file?")
    choice = input("Enter y for yes and \nn for no \n=")
    if choice.lower() == "y":
        f = open(os.path.join(os.path.dirname(__file__), filename), "a")
        data = input("Enter your data = ")
        f.write(data)
    elif choice.lower() == "n":
        f = open(os.path.join(os.path.dirname(filename)), "x")
    else:
        print("Wrong input! Try again")
    f.close()


def readfile(u):
    filename = u + ".txt"
    f = open(os.path.join(os.path.dirname(__file__), filename), "rt")
    print(f.read())
    f.close()


while True:
    print("Enter 1 for creating the file\n2 for reading the file \n3 for exit ")
    choice = int(input("Enter your choice = "))
    if choice == 1:
        print(create_file(user_details()))
    elif choice == 2:
        print(readfile(user_details()))
    elif choice == 3:
        print("Exiting!")
        break
    else:
        print("Wrong Input, Try Again")
