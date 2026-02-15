# Import the main game module from the game package
from game import game

# Entry point of the program
# This ensures the game runs only when this file is executed directly,
# and not when it is imported as a module.
if __name__ == "__main__":
    # Start the game loop
    game.run()
