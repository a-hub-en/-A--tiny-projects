filename = "shoplist.txt"

item = input()

with open(filename, "a") as f:
    f.write("\n" + item)

with open(filename, "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
        print(f"{i+1}. {lines[i].strip()}")
