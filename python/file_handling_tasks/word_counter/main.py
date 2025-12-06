filename = "text.txt"

with open(filename, "r") as f:
    text = f.read()

text = text.split(" ")
length = len(text)

print(length)