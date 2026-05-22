import random

secret_number = random.randint(1, 100)
attempts = 0

print("\n--- Number Guessing Game ---")

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break