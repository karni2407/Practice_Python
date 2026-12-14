thisdict = {
    "brand":"Ford" ,
    "model":"Mustang" ,
    "year": 1970
}

print(thisdict["brand"])
print(thisdict["model"])
print(thisdict["year"])

print("------------------------\n")

print(thisdict.keys())
print(thisdict.values())

new_dict = {
    "Name":"John" ,
    "Age": 30 ,
    "Hobbies": ["Football" , "Art" , "Piano"]
}

for i , j in new_dict.items():
    print(f"{i} : {j}")
