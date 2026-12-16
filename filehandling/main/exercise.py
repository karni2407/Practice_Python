import datetime
import os

def user_details():
    username = input("Enter your name = ")
    date = str(datetime.datetime.now())
    date = date.split(" ")
    date = date[0]
    file = username + date
    return file

def meal_data(u):
    filename = u + ".txt"
    f = open(os.path.join(os.path.dirname(__file__),filename),"a")
    meal = input("Enter your meal = ")
    data = "Meal = " + meal + "\n"
    f.write(data)
    f.close()
    return "Data Added Successfully!"

def exercise_data(u):
    filename = u + ".txt"
    f = open(os.path.join(os.path.dirname(__file__),filename),"a")
    exercise = input("Enter your exercise = ")
    data = "Exercise = " + exercise + "\n"
    f.write(data)
    f.close()
    return "Data Added Successfully!"

def read_file(u):
    filename = u + ".txt"
    f = open(os.path.join(os.path.dirname(__file__),filename),"rt")
    data = f.read()
    f.close()
    return data

while True:
    print("Enter 1 for entering meal data \n2 for entering exercise data \n3 for reading the file and \n4 for exiting")
    choice = int(input("Enter your choice = "))
    if choice == 1:
        print(meal_data(user_details()))
    elif choice == 2:
        print(exercise_data(user_details()))
    elif choice == 3:
        print(read_file(user_details()))
    elif choice == 4:
        print("Exiting")
        break
    else:
        print("Wrong Input, Try Again")