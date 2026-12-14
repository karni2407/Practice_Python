sentence = input("Enter a sentence = ")
sentence = sentence.lower()
sentence = sentence.split()
my_dictionary = {}
length = len(sentence)
i = 0
c = 0
for i in range(0,length):
    ch = sentence[i]
    c = sentence.count(ch)
    my_dictionary.update({ch:c})

print(my_dictionary)