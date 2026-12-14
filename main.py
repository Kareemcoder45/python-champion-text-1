Secret_Number = 27
print("Welcome to the Secret Number Game!")
print("I'm thinking of a number between 1 and 40.")
while True:
    guess = input("Take a guess: ")
    try:
        guess = int(guess)
        if guess < 1 or guess > 40:
            print("Please enter a number between 1 and 40.")
            continue
    except ValueError:
        print("That's not a valid number. Please try again.")
        continue

    if guess < Secret_Number:
        print("Too low! Try again.")
    elif guess > Secret_Number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the secret number!")
        break