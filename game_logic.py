# Module:       game_logic
# Description:  Controls the game data and user status within each game

import math
from constants import *

# Class:            game_control
# Description:      Manages the values that the game works with and performs calculations needed for the game
class game_control:
    # Class variables
    # Flag to show a screen update is required because the score has changed
    change = False
    # Current mode the game is in:
    #           menu              =     User is in the main menu screen
    #           how-to-play       =     User is in the how-to-play screen
    #           admin             =     User has selected to go into the content management screen
    #           inadmin           =     User is in the content management screen where tkinter is controlling the window
    #           gameover          =     User has selected to go into the content management screen
    #           ingameover        =     User is in the game over screen where tkinter is controlling the window
    #           language          =     User is in the change language screen
    #           start             =     User is in the main game screen
    mode = "menu"
    # Mouse coordinates
    m_x = 0
    m_y = 0
    # Current language - used for screen text and city names
    language = ENGLISH

    # Function:     Constructor method
    # Description:  Initialises the variables needed for each game
    # Inputs:       None
    # Outputs:      None
    def __init__(self):
        self.start_game()

    # Function:     start_game
    # Description:  Initialises the variables needed for each game, incase the game needs to be reset
    # Inputs:       None
    # Outputs:      None
    def start_game(self):
        # Number of kilometres the user has remaining - when reaches zero, the game is over
        self.remaining_km = 5000
        # Amount of cities the user has dropped on the map - counts as a score
        self.dropped_blocks = 0
        # The interval, measured in milliseconds, between each new city falling
        self.drop_interval = 5000
        # The time that the previous city was dropped
        self.drop_previous = 0
        # Flag to indicate a game over situation
        self.game_over = False
        # Counter of how many cities have been dropped so far - used to speed up block creation throughout the game
        self.blocks_created = 0

    # Function:     distance_calculation
    # Description:  Uses pythagoras to calculate the distance between the player's guess and the actual location of the
    #               city. Then this distance will be scaled up into kilometres
    # Inputs:       The position of the guess and the position of the location of the city
    # Outputs:      The distance in kilometres
    def distance_calculation(self, g_x, g_y, r_x, r_y):
        # Find the horizontal distance between the centre of the guess and the actual city
        horizontal = g_x - r_x
        # Find the vertical distance between the centre of the guess and the actual city
        vertical = g_y - r_y

        # Use pythagoras to find the distance between the two points
        addition = (horizontal ** 2) + (vertical ** 2)
        distance = math.sqrt(addition)

        # Scale the distance to give kilometres instead of pixels
        km_distance = distance * SCALE_PX_KM
        # Round this distance to 1 decimal place
        km_distance = round(km_distance , 1)
        # Return the number of kilometres
        return km_distance

    # Function:     update_score
    # Description:  Updates the user's remaining kilometres and adds to their blocks placed
    # Inputs:       The distance away their guess was from the actual location of the city
    # Outputs:      None
    def update_score(self, distance_away):
        # Subtract the distance of their guess from their remaining kilometres
        self.remaining_km -= distance_away
        # Round the distance to 1 decimal place
        self.remaining_km = round(self.remaining_km)
        # Add one to the number of cities that have been dropped so far
        self.dropped_blocks += 1
        # Flag the change so that it gets updated to the screen
        self.change = True

        # Check if the user's remaining kilometres have reached zero - detecting a game over situation
        if self.remaining_km <= 0:
            self.remaining_km = 0
            self.game_over = True

    # Function:     block_dropped
    # Description:  Decreases the interval between dropping blocks depending on how many blocks have already dropped
    # Inputs:       None
    # Outputs:      None
    def block_dropped(self):
        # Increment the count of cities created so far
        self.blocks_created += 1
        # Increase the speed of cities being created based on how many have already been created
        if self.blocks_created == 3:
            self.drop_interval = 4000
        if self.blocks_created == 5:
            self.drop_interval = 3500
        if self.blocks_created == 7:
            self.drop_interval = 3000
        if self.blocks_created == 10:
            self.drop_interval = 2000



