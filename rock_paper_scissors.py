'''
    Rock, Paper, Scissors is a classic game that resonates with folks from around the world.

    Create a rock_paper_scissors.py program where the user plays a round of Rock, Paper, Scissors against the computer.

    The rules are as follows:

    Rock beats Scissors.
    Scissors beat Paper.
    Paper beats Rock.
    First, create a player and a computer variable.

    Prompt the player to select number between 1 and 3 with input() and store it in player:

    1 is for '✊' (Rock).
    2 is for '✋' (Paper).
    3 is for '✌️' (Scissors).
    Then, use the random.randint() method to assign a number to the computer variable (1 to 3).

    Lastly, use control flow to compare the user's choice and the computer's choice, determine the winner, and print out who won.
'''
import random

player = 0
computer = 0

print ("===================")
print("Rock Paper Scissors")
print ("===================")
print("")

print("1) ✊")
print("2) ✋")
print("3) ✌️")

player = int(input("Pick a number: "))

if player == 1:
    player_choice = "✊"
elif player == 2:
    player_choice = "✋"
else:
    player_choice = "✌️"

computer = random.randint(1, 3)

if computer == 1:
    computer_choice = "✊"
elif computer == 2:
    computer_choice = "✋"
else:
    computer_choice = "✌️"

print("")
print(f'You chose: {player_choice}')
print(f'CPU chose: {computer_choice}')

if (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
    print("The player won!")
elif (computer == 1 and player == 3) or (computer == 2 and player == 1) or (computer == 3 and player == 2):
    print("The computer won!")
else:
    print("It's a tie!")