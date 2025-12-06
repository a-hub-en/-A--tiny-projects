n = int(input("Enter n: "))
count = 0
factors = []

for i in range(1, n + 1):
    if n % i == 0:
        count += 1
        factors.append(i)

print(f"Factors: {count}")