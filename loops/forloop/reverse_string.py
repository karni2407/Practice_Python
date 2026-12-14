my_str = input("Enter a word = ")
rev = ""
i = len(my_str)
print(f"Original word is {my_str}")

for i in range(i - 1 , -1 , -1): # i - 1 for last index , -1 for first index since it is 0 , -1 for reverse
    ch = my_str[i]
    rev = rev + ch

print(f"Reversed word is {rev}")
