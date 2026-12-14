word = input("Enter a word : ")
length = len(word)
n = length - 1
rev = ""

while n >= 0:
    rev = rev + word[n]
    n = n - 1

print(word)
print(rev)