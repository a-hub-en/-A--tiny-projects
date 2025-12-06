filename = "dictionary.txt"

with open(filename, "r") as f:
    lines = f.readlines()

dictionary = []
for i in range(len(lines)):
    current = lines[i].strip().split(":")
    dictionary.append(current)

word = input("Enter a word: ")

found = False
for i in range(len(dictionary)):
    if dictionary[i][0] == word:
        print(dictionary[i][1])
        found = True
        break

if not found:
    print("Word not found.")