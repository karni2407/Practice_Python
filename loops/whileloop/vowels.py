word = input("Enter a word or a sentence : ")
word = word.upper()
word = word.replace(" " , "")
print(word)
n = len(word) - 1 
vowel = 0
con = 0
while n >= 0:
    ch = word[n]
    if ch == "A" or ch == "E" or ch == "I" or ch == "O" or ch == "U":
        vowel += 1
    else:
        con += 1
    n = n - 1

print(vowel)
print(con)

