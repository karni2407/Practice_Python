num_list = [24, 12, 100, 881, 73, 67]
max = num_list[0]
min = num_list[0]
i = 0
length = len(num_list)

for i in range(0,length):
    ch = num_list[i]
    if ch > max:
        max = ch
    elif ch < min:
        min = ch

print(f"Maximum = {max}")
print(f"Minimum = {min}")
