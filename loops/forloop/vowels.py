word = input("Enter a word or sentence = ")
print(f"Your string is {word}")
word = word.lower()
word = word.replace(" " , "")
vowel = 0
for i in range(0 , len(word)):
    ch = word[i]
    if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
        vowel += 1

print(f"Vowel count = {vowel}")