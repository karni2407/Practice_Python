def maxmin(list1):
    max = list1[0]
    min = list1[0]
    i = 0

    for i in range(0 , len(list1)):
        pointer = list1[i]
        if pointer > max:
            max = pointer
        elif pointer < min:
            min = pointer

    return f"The maximum value is {max}\nThe minimum value is {min}"

mylist = [1, 44, 22, 64, 9, 87, 55, 66, 57, 54]
print(maxmin(mylist))