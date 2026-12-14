list = [12 , 43 , 65 , 98 , 55 , 11 , 53]
print(f"Unsorted list = {list}")

for i in range(len(list)):
    for j in range(len(list) - i - 1):
        if list[j] > list[j + 1]:
            list[j] , list[j + 1] = list[j + 1] , list[j]

print(f"Sorted list = {list}")