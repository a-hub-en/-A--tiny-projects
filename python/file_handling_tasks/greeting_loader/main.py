filename = "names.txt"

with open(filename, "r") as f:
    lines = f.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

for i in lines:
    print(f"Hello, {i}!")