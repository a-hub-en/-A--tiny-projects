word = input()
arr = ["a","i","e","o","u"]
count = 0

for i in range(len(word)):
    if word.lower()[i] in arr:
        count += 1

print(f"Number of vowels: {count}")