grades = int(input("Enter your grades = "))
print(grades)
if grades > 100:
    print(f"{grades} is not a valid number !")
elif grades <= 100 and grades >= 90:
    print("Damn Son , You Cooked !")
elif grades <90 and grades >= 80:
    print("Well Done !")
elif grades < 80 and grades >= 70:
    print("Good Enough !")
elif grades < 70 and grades >= 60:
    print("Do Better Next Time !")
elif grades < 60:
    print("Get Out , You moron !")
