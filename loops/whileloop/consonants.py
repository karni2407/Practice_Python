word = input("Enter a word = ")
word = word.lower()
vowels = ["a" , "e" , "i" , "o" , "u" , " "]
i = 0
c = 0
while i < len(word):
    ch = word[i]
    if ch not in vowels:
        c += 1
    i += 1

print(f"Consonants = {c}")

