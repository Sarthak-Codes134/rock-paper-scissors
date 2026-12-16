import random

print("ROCK PAPER SCISSORS - By Sarthak")

while True:
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)

    user = input("Type rock, paper or scissors: ").lower().strip()

    print("Computer picked: ", computer)
    print("You picked: ", user)

    if user == computer:
        print("It's a DRAW!")
    elif user == "rock" and computer == "scissors":
        print("You WIN!")
    elif user == "paper" and computer == "rock":
        print("You WIN!")
    elif user == "scissors" and computer == "paper":
        print("You WIN!")
    else:
        print("Computer WINS!")

