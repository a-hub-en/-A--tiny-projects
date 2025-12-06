text = input("Numbers: ")
target = int(input("Target: "))

parts = text.split()
nums = [int(p) for p in parts]

found = False

for i in range(len(nums)):
    for j in range(len(nums)):
        if i != j and nums[i] + nums[j] == target:
            found = True
            break
    if found:
        break

if found:
    print("Yes")
else:
    print("No")