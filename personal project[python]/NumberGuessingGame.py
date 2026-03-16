# Secret number
secret_number = 7  

# Ask the user to guess
guess = int(input("Guess the secret number: "))

# Check the guess
if guess < secret_number:
    print("Too low")
elif guess > secret_number:
    print("Too high")
else:
    print("Correct!")
