while True:
    word = input("Enter a word = ")
    word = word.strip()
    ch = " "
    if ch in word:
        print("Please enter only a word.")
        continue
    else:
        break

print(word)

rev = ""
i = 0

for i in range(len(word) - 1, -1 , -1):
    ch = word[i]
    rev = rev + ch

if word == rev:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")
    