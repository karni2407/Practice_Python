def shape_calculator():
    options = """
---------------------
\t1 for Circle
\t2 for Rectangle
\t3 for Square
\t4 for Triangle
\t5 for Exit
---------------------
"""
    print(options)
    while True:
        try:
            choice = int(input("Choose Your Shape = "))
            if choice == 1:
                radius = float(input("Enter the radius of the circle = "))
                option = input("""Choose the correct option.
                \tC for Circumference
                \tA for Area
                \tD for Diameter
                \t=""")
                if option.upper() == "C":
                    print(f"Circumference of the Circle = {2 * 3.14 * radius:.2f}")
                elif option.upper() == "A":
                    print(f"Area of the Circle = {3.14 * radius * radius:.2f}")
                elif option.upper() == "D":
                    print(f"Diameter of the Circle = {2 * radius:.2f}")
                else:
                    print("Wrong Input!")
                    continue

            elif choice == 2:
                length = float(input("Enter the length of the rectangle = "))
                breadth = float(input("Enter the breadth of the rectangle = "))
                option = input("""Choose the correct option.
                \tP for Perimeter
                \tA for Area
                \tD for Diagonal Length
                \t=""")
                if option.upper() == "P":
                    print(f"Perimeter of the Rectangle = {2 * (length + breadth):.2f}")
                elif option.upper() == "A":
                    print(f"Area of the Rectangle = {length * breadth:.2f}")
                elif option.upper() == "D":
                    print(
                        f"Diagonal Length of the Rectangle = {((length ** 2) + (breadth ** 2)) ** 0.5:.2f}"
                    )
                else:
                    print("Wrong Input!")
                    continue

            elif choice == 3:
                length = float(input("Enter the length of the square = "))
                option = input("""Choose the correct option.
                \tP for Perimeter
                \tA for Area
                \tD for Diagonal Length
                \t=""")
                if option.upper() == "P":
                    print(f"Perimeter of the Square = {4 * length:.2f}")
                elif option.upper() == "A":
                    print(f"Area of the Square = {length * length:.2f}")
                elif option.upper() == "D":
                    print(
                        f"Diagonal Length of the Square = {length * ((2) ** 0.5):.2f}"
                    )
                else:
                    print("Wrong Input!")
                    continue

            elif choice == 4:
                s1 = float(input("Enter the first side of the triangle = "))
                s2 = float(input("Enter the second side of the triangle = "))
                s3 = float(input("Enter the third side of the triangle = "))
                if not (s1 + s2 > s3 and s2 + s3 > s1 and s1 + s3 > s2):
                    print("Invalid Triangle!")
                    continue

                option = input("""Choose the correct option.
                \tP for Perimeter
                \tA for Area
                \tS for Semi-Perimeter
                \t=""")
                if option.upper() == "P":
                    print(f"Perimeter of the Triangle = {s1 + s2 + s3:.2f}")
                elif option.upper() == "A":
                    sp = (s1 + s2 + s3) / 2
                    print(
                        f"Area of the Triangle = {(sp * (sp - s1) * (sp - s2) * (sp - s3)) ** 0.5:.2f}"
                    )
                elif option.upper() == "S":
                    print(f"Semi-Perimeter of the Triangle = {(s1 + s2 + s3) / 2:.2f}")
                else:
                    print("Wrong Input!")
                    continue

            elif choice == 5:
                return "Goodbye!"

            else:
                print("Wrong Input!")
                continue

        except ValueError:
            print("Wrong Value Data Type Entered!")


shape_calculator()
