a = int(input("Enter the first side = "))
b = int(input("Enter the second side = "))
c = int(input("Enter the third side = "))

if a + b > c and b + c > a and a + c > b:
    print("The given sides can form a triangle ")
else:
    print("The given sides cannot form a triangle ")
