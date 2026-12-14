sentence = input("Enter a sentence = ")
sentence = sentence.lower()
sentence = sentence.split()
new_list = []
length = len(sentence)
i = 0

for i in range(0,length):
    ch = sentence[i]
    if len(ch) >= 5:
        print(ch)
    else:
        continue