"""Main Game Menu"""

from games.rock_paper_scissors import play
from games.player_choice import get_player_choice
from games.computer_choice import get_computer_choice
from games.winner import determine_winner


def display_menu():
    """Display the main menu."""
    print("\n" + "="*50)
    print("   WELCOME TO THE GAME MENU")
    print("="*50)
    print("\n1. Rock - Paper - Scissors")
    print("2. Exit")
    print("-"*50)


def get_menu_choice():
    """Get valid menu choice from user."""
    while True:
        choice = input("Enter your choice (1/2): ").strip()
        if choice in ['1', '2']:
            return choice
        print("Invalid choice! Please enter 1 or 2.")


def main():
    """Main function - runs the game menu."""
    print("\n🎮 WELCOME TO THE SIMPLE GAMES 🎮")
    
    while True:
        display_menu()
        choice = get_menu_choice()
        
        if choice == '1':
            print("\n" + "="*50)
            print("   ROCK - PAPER - SCISSORS GAME")
            print("="*50)
            
            # Call all functions
            player_choice = get_player_choice()
            computer_choice = get_computer_choice()
            
            print(f"\nYou chose: {player_choice}")
            print(f"Computer chose: {computer_choice}")
            
            winner = determine_winner(player_choice, computer_choice)
            
            if winner == "tie":
                print("\n🤝 IT'S A TIE! Well played!")
            elif winner == "player":
                print("\n🎉 YOU WIN! Great job!")
            else:
                print("\n💻 COMPUTER WINS! Better luck next time!")
        elif choice == '2':
            print("\n👋 Thanks for playing! Goodbye!")
            break
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
