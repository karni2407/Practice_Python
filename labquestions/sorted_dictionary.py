def sortdict(my_dict):
    sortedvalues = sorted(my_dict.values())
    return sortedvalues


print("Arrange the following --->")
d = {"John": 35, "Mike": 37, "David": 29, "Tony": 32}
print(d)
print("Original sequence = ", d.values())
print("After sorting = ", sortdict(d))
