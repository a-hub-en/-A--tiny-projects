n = int(input("How many words: "))
arr = [] 

for i in range(n):
    inp = input(f"Enter word {i+1}: ")
    if inp not in arr:
        arr.append(inp)


print(arr)