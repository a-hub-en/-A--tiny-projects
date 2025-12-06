inp = int(input("Enter a number: "))
total = 0

for i in range(1, inp+1, 2):
    total += i

if inp < 1: total = 0

print(f"Total: {total}")