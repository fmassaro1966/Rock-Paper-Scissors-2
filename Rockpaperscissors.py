

# Options for the game
import random


choices = ["rock", "paper", "scissors"]

# Function to determine the winner
def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "You win!"
    else:
        return "Computer wins!"

# Main game loop
def play_game():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        player_choice = input("Enter your choice (rock, paper, scissors or 'quit' to exit): ").lower()
        if player_choice == "quit":
            print("Thanks for playing! Goodbye!")
            break
        if player_choice not in choices:
            print("Invalid choice. Please try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(player_choice, computer_choice)
        print(result)

# Start the game
play_game()