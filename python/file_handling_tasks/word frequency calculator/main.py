file = "words.txt"
arr_2d = []

dictionary = {}

with open(file, "r") as f:
    lines = f.readlines()

for i in lines:
    arr_2d.append(i.split())

for row in arr_2d:
    for col in row:
        dictionary[col] = dictionary.get(col, 0) + 1

print(f"apple: {dictionary['apple']}")
print(f"orange: {dictionary['orange']}")
print(f"banana: {dictionary['banana']}")