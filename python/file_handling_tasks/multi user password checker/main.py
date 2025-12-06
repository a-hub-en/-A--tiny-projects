filename = "users.txt"

with open(filename, "r") as f:
    lines = f.readlines()

username = input("Enter your username: ")
password = input("Enter your password: ")

found = False
for i in range(len(lines)):
    current = lines[i].strip().split(",")
    stored_username = current[0]
    stored_password = current[1]

    if stored_username == username:
        found = True
        if stored_password == password:
            print("Access granted!")
        else:
            print("Access denied!")
        break

if not found:
    print("User not found.")