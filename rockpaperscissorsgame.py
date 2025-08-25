import random


options = ("rock", "paper", "scissors")
running = True

while running:

    computer = random.choice(options)
    player = None

    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ")

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("IT'S A TIE!")
    elif player == "rock" and computer == "scissors":
        print("YOU WIN!")
    elif player == "paper" and computer == "rock":
        print("YOU WIN!")
    elif player == "scissors" and computer == "paper":
        print("YOU WIN!")
    else:
        print("THE COMPUTER WINS!")

    if not input("Play again? (y/n): ").lower() == "y":
        running = False

    print("THANKS FOR PLAYING!")
