num_list = [24 , 12 , 100 , 881 , 73 , 67]
length = len(num_list)
max = num_list[0]
secondmax = num_list[0] 

for i in range(0 , length):
    if num_list[i] > max:
        secondmax = max
        max = num_list[i]
    elif num_list[i] > secondmax and num_list[i] != max:
        secondmax = num_list[i]

print(f"The list = {num_list}")
print(f"The largest number = {max}")
print(f"The second largest = {secondmax}")
