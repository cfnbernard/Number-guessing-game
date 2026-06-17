import random


def play_game():
    """Run a single round of the number guessing game."""
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("\n🎯 Welcome to the Number Guessing Game!")
    print(f"I've picked a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print(f"Attempts remaining: {remaining}")

        # Get and validate user input
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("⚠️  Please enter a valid whole number.\n")
            continue

        if guess < 1 or guess > 100:
            print("⚠️  Please guess a number between 1 and 100.\n")
            continue

        attempts += 1

        if guess < secret:
            print("📉 Too low! Try higher.\n")
        elif guess > secret:
            print("📈 Too high! Try lower.\n")
        else:
            print(f"🎉 Correct! The number was {secret}.")
            print(
                f"You got it in {attempts} attempt{'s' if attempts > 1 else ''}!\n")
            return True

    print(
        f"💀 Out of attempts! The number was {secret}. Better luck next time!\n")
    return False


def main():
    wins = 0
    rounds = 0

    while True:
        rounds += 1
        if play_game():
            wins += 1

        print(
            f"📊 Score: {wins} win{'s' if wins != 1 else ''} out of {rounds} round{'s' if rounds != 1 else ''}")
        again = input("Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThanks for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
