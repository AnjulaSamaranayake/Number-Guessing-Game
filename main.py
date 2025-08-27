import random

def generate_random_number():

    # genarate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    max_attempts = 10  #Optionally added
    attempts = 0      

    print("-" *50)
    print("Welcome to the Number Guessing Game!")
    print("-" *50)

    print(f"I have selected a number between 1 and 100. Can you guess it?")
    print(f"Important Note: You have {max_attempts} attempts to guess the number.")
    print(f"LESSGO!!!")
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please guess a number within the range of 1 to 100.")
                continue

            attempts += 1

            if guess == secret_number:
                print(f"Congratulations! You've guessed the number {secret_number} correctly in {attempts} attempts!")

                #Ask if user plays again
                play_again = input("Do you want to play again? (yes/no): ").strip().lower()
                if play_again in ['yes', 'y']:
                    generate_random_number()
                elif play_again in ['no', 'n']:
                    print("Thank you for playing! Goodbye!")
                else:
                    print("Invalid input. Exiting the game.")
                return  # Exit after win or replay prompt

            elif guess < secret_number:
                print("Too low! Try again.")

            else:
                print("Too high! Try again.")
            
            # show remaining attempts
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts left.")
            print("-" *50)
            continue

        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

    # If user runs out of attempts
    print(f"Sorry, you've used all your attempts. The correct number was {secret_number}. Better luck next time!")
    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again in ['yes', 'y']:
        generate_random_number()
    elif play_again in ['no', 'n']:
        print("Thank you for playing! Goodbye!")
    else:
        print("Invalid input. Exiting the game.")


if __name__ == "__main__":
    generate_random_number()