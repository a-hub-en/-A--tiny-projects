text = input("Numbers: ")
parts = text.split()

maximum = None
arr = []

for p in parts:
    num = int(p)
    if maximum is None or num > maximum:
        maximum = num
    arr.append(str(maximum))

print(" ".join(arr))
