import random

while True:
    user_action=input("Enter a choice(Rock,paper,scissors):")
    possible_actions=["rock","paper","scissors"]

    computer_actions=random.choice(possible_actions)
    print(f"\n you chose {user_action}, computer chose {computer_actions}")

    if user_action == computer_actions:
        print("both players selected{user_action}.It's a tie.")
    elif user_action=="rock":
        if computer_actions=="scissors":
            print("rock smashes scissors! You win.")
        else:
            print("paper covers rock! you lose.")
    elif user_action=="paper":
        if computer_actions=="rock":
            print("paper covers rock! You win.")
        else:
            print("scissors cuts paper! You lose.")
    elif user_action=="scissors":
        if computer_actions=="paper":
            print("scissors cuts paper! You win.")
        else:
            print("Rock smashes scissors! you lose.")
    play_again=input("play again? (y/n):")
    if play_again != "y":
        break

    