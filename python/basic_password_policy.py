password = input("Enter a password: ")

if len(password) < 8:
    print("Too short")
elif not any(char.isdigit() for char in password):
    print("No digit")
else:
    print("Valid")