
import random  # Import random module

play_again = "yes"

while play_again == "yes":

    secret_number = random.randint(1, 100)  # Generate random number

    guess = 0
    attempts = 0

    while guess != secret_number:

        try:
            guess = int(input("Guess a number between 1 and 100: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed the correct number.")
            print("Total attempts:", attempts)

        elif guess < secret_number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")

    play_again = input(
        "Do you want to play again? (yes/no): "
    ).lower()

print("Thank you for playing!")
