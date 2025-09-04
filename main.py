import random

print("Welcome to Guess the Secret Number! 🔢")
print("You have 5 tries to guess the Secret Number!")
secret = random.randint(1, 100)
guess = 0
times_guessed = 0

while guess != secret and times_guessed != 5:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print("🎉 You got it! The number was", secret)
    times_guessed += 1
    if guess == secret:
        print("You took " + str(times_guessed) + " tries!")

    if guess == secret or times_guessed == 5:
        play_again = input("Play again (yes/no)?")
        if play_again.lower() == "yes":
            times_guessed = 0
            secret = random.randint(1, 100)
        else:
            print(play_again.lower())