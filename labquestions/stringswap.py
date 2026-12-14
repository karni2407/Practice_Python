def check_swap(s1, s2):
    if len(s1) < 2 or len(s2) < 2:
        print("Both strings must have atleast two characters")


str1 = input("Enter the first string = ")
str2 = input("Enter the second string = ")

check_swap(str1, str2)

new_str1 = str2[:2] + str1[2:]
new_str2 = str1[:2] + str2[2:]

print(new_str1, new_str2)
