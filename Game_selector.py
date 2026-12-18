from number_guessing_game import number_guessing_game
from rock_paper_scissors import rock_paper_scissors


while True:
    print("\nWelcome to My Game Selector!")
    print("\n======= This is the Main Menu! =======\n")
    print("1. Number Guessing Game")
    print("2. Rock, Paper, Scissors")
    print("3. Exit")

    select_game = input("\nSelect what game you would like to play: ")

    if select_game == "1":
        print("You selected to play the number guessing game!")
        number_guessing_game()
    elif select_game == "2":
        print("You selected to play Rock, Paper, Scissors!")
        rock_paper_scissors()
    elif select_game == "3":
        print("\nYou selected to end the program!")
        print("Thank you for playing!")
        break
