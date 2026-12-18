def rock_paper_scissors():
    import random

    print("Welcome to Rock, Paper, Scissors.")
    valid_choices = ["rock", "paper", "scissors"]


    play_again = "yes"
    player_score = 0
    computer_score = 0


    def determine_winner(user_choice, computer_choice):
        if user_choice == computer_choice:
            result = "draw"
        elif user_choice == "rock" and computer_choice == "scissors":
            result = "You win!"
        elif user_choice == "scissors" and computer_choice == "paper":
            result = "You win!"
        elif user_choice == "paper" and computer_choice == "rock":
            result = "You win!"
        else:
            result = "You lose!"
        return(result)

    def get_computer_choice(valid_choices):
        computer_choice = random.choice(valid_choices)
        return computer_choice

    def get_user_input(valid_choices):
        user_choice = input("Enter either rock, paper, or scissors: ").lower()
        while True:
            if user_choice not in valid_choices:
                print("Invalid response! Please try again.")
                user_choice = input("Enter either rock, paper, or scissors: ")
            else:
                return user_choice

    while play_again == "yes":
        user_choice = get_user_input(valid_choices)

        print(f"You chose: {user_choice}")

        computer_choice = get_computer_choice(valid_choices)

        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        print(result)

        if result == "You win!":
            player_score += 1
        elif result == "You lose!":
            computer_score += 1

        play_again = input("Do you want to play again? (yes/no): ").lower()

    print("Thank you for playing!")
    print(f"Your score: {player_score}")
    print(f"Computer_score: {computer_score}")

rock_paper_scissors
