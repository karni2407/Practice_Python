word = input("Enter a word or sentence = ")
word = word.lower()

vowels = ["a" , "e" , "i" , "o" , "u" , " "]
i = 0
count = 0
for i in range(0 , len(word)):
    ch = word[i]
    if ch not in vowels:
        count += 1

print(f"The number of consonants are {count}")