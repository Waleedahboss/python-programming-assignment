# rock_paper_scissors.py - Client 05
import random

def play():
    print("::: RUNNING :::")
    print("Welcome to Rock, Paper, Scissors Game!")
    
    # List of available options
    game_options = ["rock", "paper", "scissors"]
    
    while True:
        # Get input from the user
        selected_option = input("Enter rock, paper, or scissors (or type 'quit' to end): ").lower().strip()
        
        if selected_option == 'quit':
            print("Thanks for playing!")
            break
            
        if selected_option not in game_options:
            print("Invalid selection. Please choose rock, paper, or scissors.")
            continue
            
        # Computer makes a random selection
        computer_choice = random.choice(game_options)
        print("Computer chose: " + computer_choice)
        
        # Determine the winner using basic if/else rules
        if selected_option == computer_choice:
            print("It's a tie match!")
        elif selected_option == "rock" and computer_choice == "scissors":
            print("You win! Rock beats scissors.")
        elif selected_option == "scissors" and computer_choice == "paper":
            print("You win! Scissors beats paper.")
        elif selected_option == "paper" and computer_choice == "rock":
            print("You win! Paper beats rock.")
        else:
            print("Computer wins this round!")
        print("::: RUNNING :::\n")

if __name__ == '__main__':
    play()
