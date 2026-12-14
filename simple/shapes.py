menu = """
-------------------------
\t1) circle
\t2) rectangle
\t3) square
\t4) exit
\t Choose an option correctly.
-------------------------
"""
while True:
    print(menu)
    choice = int(input("\t>>"))

    # for circle
    if choice == 1:
        radius = float(input("Enter the radius of the circle = "))
        option = input("""Choose the correct option.
        \tc - circumference              
        \ta - area
        \td - diameter             
        \t>>""")
        if option == "c" or option == "C":
            print(
                f"The circumference is {2 * 3.14 * radius}"
            )  # f is used so that we do not have to add commas between the variables and strings that we want to print
        elif option == "a" or option == "A":
            print(f"The area is {3.14 * radius}")
        elif option == "d" or option == "D":
            print(f"The diameter is {2 * radius}")
        else:
            print("Something went wrong please choose the correct option next time ")

    # for rectangle
    elif choice == 2:
        length = float(input("Enter the length of the rectangle = "))
        breadth = float(input("Enter the breadth of the rectangle = "))
        option = input("""Choose the correct option.
        \tp - perimeter              
        \ta - area
        \td - diagonal length             
        \t>>""")
        if option == "p" or option == "P":
            print(f"The perimeter is {2 * (length + breadth)}")
        elif option == "a" or option == "A":
            print(f"The area is {length * breadth}")
        elif option == "d" or option == "D":
            print(f"The diagonal length is {((length ** 2) + (breadth ** 2)) ** 0.5}")
        else:
            print("Something went wrong please choose the correct option next time ")

    # for square
    elif choice == 3:
        length = float(input("Enter the length of the sqauare = "))
        option = input("""Choose the correct option.
        \tp - perimeter              
        \ta - area
        \td - diagonal              
        \t>>""")
        if option == "p" or option == "P":
            print(f"The perimeter is {length * 4}")
        elif option == "a" or option == "A":
            print(f"The area is {length ** 2}")
        elif option == "d" or option == "D":
            print(f"The diagonal length is {length * ((2) ** 0.5)}")
        else:
            print("Something went wrong please choose the correct option next time ")

    # exit
    elif choice == 4:
        break

    # invalid input
    else:
        print("Something went wrong please choose the correct option next time ")
