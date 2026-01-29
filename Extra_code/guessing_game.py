import random

def guessing_game():
    """A simple number guessing game"""
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False
    
    print("=" * 50)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("=" * 50)
    
    while not guessed:
        try:
            # Get user input
            guess = int(input("\nGuess the number: "))
            
            # Validate input
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
            
            attempts += 1
            
            # Check the guess
            if guess == secret_number:
                print(f"\n🎉 Correct! You found the number {secret_number}!")
                print(f"It took you {attempts} attempt(s).")
                guessed = True
                
            elif guess < secret_number:
                print(f"❌ Too low! Try a higher number.")
                
            else:
                print(f"❌ Too high! Try a lower number.")
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    
    # Ask to play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again in ['yes', 'y']:
        guessing_game()
    else:
        print("Thanks for playing!")


if __name__ == "__main__":
    guessing_game()
