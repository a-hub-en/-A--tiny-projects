arr = input("Items (space-separated): ").split()
k = int(input("k: "))

k = k % len(arr)

for i in range(k):
    arr.insert(0, arr[len(arr)-1])
    arr.pop(len(arr)-1)

print(arr)