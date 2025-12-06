k = int(input("How many numbers: "))
arr = []

for i in range(k):
    arr.append(int(input()))

abc = sorted(arr)
minimum = min(arr)
maximum = max(arr)
mean = sum(arr) / k

if k % 2 == 0:
    median = (abc[k//2 - 1] + abc[k//2]) / 2
else:
    median = abc[k//2]

print(f"Min:{minimum} Max:{maximum} Mean:{mean} Median:{median}")