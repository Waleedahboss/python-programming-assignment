# number_guessing.py - Client 05
import random

def start_guessing_game():
    print("::: RUNNING :::")
    print("I have picked a random number between 1 and 100.")
    print("Can you try to guess what it is?")
    print("::: RUNNING :::")
    
    target_number = random.randint(1, 100)
    score_counter = 0
    
    while True:
        try:
            current_guess = int(input("Enter your guess number: "))
            score_counter = score_counter + 1
            
            if current_guess == target_number:
                print(f"Correct! You guessed the number in {score_counter} attempts.")
                break
            elif current_guess > target_number:
                print("Too high! Try a lower number.")
            else:
                print("Too low! Try a higher number.")
                
        except ValueError:
            print("Invalid format input code. Please type a whole number integer.")

if __name__ == '__main__':
    start_guessing_game()
