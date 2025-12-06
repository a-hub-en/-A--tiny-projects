age = int(input())

if age < 12:
    price = 5
elif age <= 17:
    price = 7
else:
    price = 10

print(f"£{price}")