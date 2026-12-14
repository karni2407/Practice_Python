num_list = [24, 12, 100, 881, 73, 67]
print(num_list)
max = num_list[0]
second_max = num_list[0]
length = len(num_list)
i = 0

while i < length:
    ch = num_list[i]
    if ch > max:
        second_max = max
        max = ch
    elif ch < second_max and ch != max:
        second_max = ch
    i += 1

print(f"Largest = {max}")
print(f"Second Largest = {second_max}")
