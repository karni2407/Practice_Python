students = {"Alice": 85, "Bob": 72, "Charlie": 90, "David": 60, "Eva": 95}
student_marks = []
new_dictionary = {}
student_marks.extend(students.values())
student_marks = sorted(student_marks , reverse= True)


print("Marks Highest To Lowest")
print("-----------------------")
for marks in student_marks:
    for name in students:
        if students[name] == marks:
            print(f"{name} : {marks}")
            if marks < 70:
                new_dictionary.update({name:marks})

print("Marks Less Than 70")
print("-----------------------")
print(new_dictionary)
