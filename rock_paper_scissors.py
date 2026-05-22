import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user, computer):
    if user == computer:
        return "It's a draw!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "You win!"
    else:
        return "Computer wins!"

while True:
    print("\n--- Rock Paper Scissors ---")
    user_choice = input("Enter your choice (rock/paper/scissors or quit): ").lower()

    if user_choice == "quit":
        print("Game ended.")
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice!")
        continue

    computer_choice = get_computer_choice()

    print("Computer chose:", computer_choice)
    print(determine_winner(user_choice, computer_choice))