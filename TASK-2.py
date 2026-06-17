import random

def play_guessing_game():
    print("=========================================")
    print(" Welcome to the Number Guessing Game! ")
    print("=========================================")
    print("I am thinking of a number between 1 and 100.")
    print("Can you guess what it is?\n")
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed_correctly = False
    while not guessed_correctly:
        user_input = input("Enter your guess: ").strip()

        # Input safety check: make sure the user entered a valid number
        if not user_input.isdigit():
            print(" Invalid input! Please enter a whole number between 1 and 100.")
            continue  # Skip to the next loop iteration without counting as an attempt

        # Convert the string input to an integer
        guess = int(user_input)
        attempts += 1  # Record this valid attempt

        # Conditional checks to guide the player
        if guess < secret_number:
            print(" Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"\n Congratulations! You found the number {secret_number}!")
            print(f"It took you {attempts} attempts to get it right.")
            guessed_correctly = True


if __name__ == "__main__":
    play_guessing_game()
