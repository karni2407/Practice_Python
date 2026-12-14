def pythagoras(a,b,c):
    answer = ""
    sides = [a , b , c]
    sides.sort()
    lhs = sides[0]**2 + sides[1]**2
    hypotenuse = sides[2]**2
    if lhs == hypotenuse:
        answer = "The sides form a right angled triangle!"
    else:
        answer = "The sides do not form a right angled triangle!"
    return answer

x = int(input("Enter the first side = "))
y = int(input("Enter the second side = "))
z = int(input("Enter the third side = "))

print(pythagoras(x,y,z))
