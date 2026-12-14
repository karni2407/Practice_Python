my_str = input("Enter a string = ")
new_str = my_str
my_str = my_str.replace(" ","")
u = 0
l = 0
length = len(my_str)
i = 0
print(my_str)

for i in range(0,length):
    ch = my_str[i]
    if ch.isupper():
        u += 1
    else:
        l += 1


print(f"{new_str} has {u} uppercase letters and {l} lowercase letters")
if u > l:
    print(f"{new_str} has more uppercase letters")
elif l > u:
    print(f"{new_str} has more lowercase letters")
else:
    print(f"{new_str} has equal amounts of uppercase and lowercase letters")
    
        