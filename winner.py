"""Determine winner logic for rock-paper-scissors game."""


def determine_winner(player, computer):
    """Determine the winner of rock-paper-scissors game."""
    if player == computer:
        return "tie"
    
    wins = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
    return "player" if wins[player] == computer else "computer"
