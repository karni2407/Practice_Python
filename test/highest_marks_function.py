# question10
students = {"Alice": 85, "Bob": 72, "Charlie": 90, "David": 60, "Eva": 95}


def highest_marks(dictionary):
    sortedvalues = sorted(dictionary.values(), reverse=True)
    highest = sortedvalues[0]
    for key, value in dictionary.items():
        if value == highest:
            print(f"The highest marks were {highest} scored by {key}")


def less_than_70(dictionary):
    sortedmarks = sorted(dictionary.values(), reverse=True)
    below_seventy = []
    for i in range(0, len(sortedmarks)):
        current = sortedmarks[i]
        if current < 70:
            below_seventy.append(current)
        else:
            continue
    for key, value in dictionary.items():
        if value in below_seventy:
            print(f"{key} has less than 70 marks which are {value}")


highest_marks(students)
less_than_70(students)
