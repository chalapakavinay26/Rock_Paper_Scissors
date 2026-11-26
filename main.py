import random


def get_winner(player, computer):
    if player == computer:
        return "tie"
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        return "player"
    else:
        return "computer"


def play_game():
    choices = ["rock", "paper", "scissors"]
    player_score = 0
    computer_score = 0

    print("\n=== Rock Paper Scissors ===")
    print("(rock), (paper), or (scissors) select now!\n")

    while True:
        player_choice = input("your choice (rock/paper/scissors): ").strip().lower()
        if player_choice not in choices:
            print("wrong option! please 'rock', 'paper', or 'scissors' enter now.\n")
            continue

        computer_choice = random.choice(choices)
        print(f"computer selected: {computer_choice}")

        result = get_winner(player_choice, computer_choice)
        if result == "player":
            player_score += 1
            print("super! this round you win!")
        elif result == "computer":
            computer_score += 1
            print("this round computer win!")
        else:
            print("match is tie!")

        print(f"score -> you: {player_score} | computer: {computer_score}\n")

        again = input("play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n=== Final Score ===")
            print(f"you: {player_score} | computer: {computer_score}")
            if player_score > computer_score:
                print("totally you are the winner!")
            elif computer_score > player_score:
                print("totally computer is the winner. play again!")
            else:
                print("totally match is tie!")
            break


if __name__ == "__main__":
    play_game()
