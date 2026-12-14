def secondlargest(list1):
    length = len(list1)
    i = 0
    max = list1[0]
    second_max = list1[0]

    for i in range(0,length):
        ch = list1[i]
        if ch > max:
            second_max = max
            max = ch
        elif ch > second_max and ch != max:
            second_max = ch

    return second_max

def secondsmallest(list1):
    length = len(list1)
    i = 0
    min = list1[0]
    second_min = list1[0]

    for i in range(0,length):
        ch = list1[i]
        if ch < min:
            second_min = min
            min = ch
        elif ch < second_min and ch != min:
            second_min = ch

    return second_min

num_list = [24, 12, 100, 881, 73, 67]
print(num_list)
print(secondlargest(num_list))
print(secondsmallest(num_list))