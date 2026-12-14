mylist = [23, -55, 34, -22, 23, -17, 82, 55, -12, 55]
print(mylist)
positive = []
negative = []
length = len(mylist)
i = 0

while i < length:
    ch = mylist[i]
    if ch > 0:
        positive.append(ch)
    elif ch < 0:
        negative.append(ch)
    else:
        continue
    i += 1

print(f"Positive = {positive}")
print(f"Negative = {negative}")
