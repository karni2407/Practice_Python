import os

def printline(u,num):
    num = int(input("Enter the line number = "))
    num -= 1
    f = open(os.path.join(os.path.dirname(__file__),u),"rt")
    data = f.readlines()
    f.close()
    return data[num]

while True:
    print("Enter 1 for reading your specific line or 2 for exit")
    choice = int(input("Enter your choice = "))
    if choice == 1:
        filename = input("Enter the filename = ")
        n = 0
        print(printline(filename,n))
    elif choice == 2:
        print("Exiting")
        break
    else:
        print("Wrong Input")
