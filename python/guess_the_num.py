secret = 7
attempts = 3

for i in range(attempts):
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct!")
        break
else:
    print("Out of attempts")