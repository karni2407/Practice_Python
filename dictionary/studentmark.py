student_data = {}

while True:
    choice = int(input("Choose: \n1. For providing student information \n2.For viewing student marks \n="))
    if choice == 1:
        name = input("Enter student name = ")
        marks = input("Enter student marks = ")
        student_data.update({name:marks})
    elif choice == 2:
        print(f"Student marks = {student_data}")
        break
    else:
        print("Wrong input , Please try again!")

allmarks = list(student_data.values())
allmarks.sort(reverse = True)
print(f"Highest Marks = {allmarks[0]}")
print(f"Lowest Marks = {allmarks[-1]}")
