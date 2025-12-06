filename = "testscores.txt"

with open(filename, "r") as f:
    lines = f.readlines()

for i in range(len(lines)):
    current = lines[i].strip().split(",")
    sum_val = 0
    for j in range(1, len(current)):
        sum_val = sum_val + int(current[j])
    sum_val = sum_val / (len(current) - 1)
    print(f"{current[0]}: {sum_val}")