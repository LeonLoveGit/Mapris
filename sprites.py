# Module:           spites
# Description:      Defines classes which control on-screen graphics

import pygame , os
from game_logic import *

# Class:            pointer
# Description:      Manages an on-screen mouse-pointer
class pointer(pygame.sprite.Sprite):
    # Function:     Class Constructor
    # Description:  initialises the screen to be drawn to and the pointer image
    # Inputs:       Width of the pointer, Height of the pointer, screen to draw to
    # Outputs:      None
    def __init__(self, width, height, screen):
        pygame.sprite.Sprite.__init__(self)
        # Screen the pointer will be displayed on
        self.screen = screen
        # Dimensions of the crosshair rectangle
        self.image = pygame.Surface((width, height))
        # The image of the crosshair, which will go onto of the rectangle
        self.image = pygame.image.load(os.path.join('sprites', 'CrossHairs.png'))

    # Function:     Pointer update method
    # Description:  Draws the pointer to the screen (to be called each frame)
    # Inputs:       None
    # Outputs:      None
    def update(self):
        # Get position of new mouse coordinates
        m_x, m_y = pygame.mouse.get_pos()
        # Display the crosshair at the coordinates of the mouse, while centralising the crosshair
        self.screen.blit(self.image, (m_x - 5, m_y - 5))

# Class:            Block
# Description:      Base class for all onscreen sprites
class block(pygame.sprite.Sprite):
    # Function:     Class constructor
    # Description:  initialises a basic shape and a screen to draw to
    # Inputs:       Screen to draw to, position and size of the block
    # Outputs:      None
    def __init__(self, screen, x, y, width, height):
        pygame.sprite.Sprite.__init__(self)
        # Screen that the block will display to
        self.game_window = screen
        # Dimensions of the block rectangle
        self.image = pygame.Surface((width, height))
        # TODO
        self.rect = self.image.get_rect()
        # Coordinates where the block rectangle will be displayed
        self.rect.x = x
        self.rect.y = y

    # Function:     Block update method
    # Description:  Draws the block to the screen (to be called each frame)
    # Inputs:       None
    # Outputs:      None
    def update(self):
        # Display the block
        self.game_window.blit(self.image, (self.rect.x, self.rect.y))

# Class:            Text block
# Description:      Manages on-screen sprites that include text in a border
class text_block(block):
    # Function:     Constructor method
    # Description:  Initialises the text which is displayed and calls the base constructor
    # Inputs:       Screen to draw to, position of text block, Text to display, font size to use for the text
    # Outputs:      None
    def __init__(self, screen, x, y, content , font_size):
        # The text which will be displayed in the block
        self.content = content
        # The font which the text will be displayed in, along with the font size
        self.font = pygame.font.Font("chinese.msyh.ttf", font_size)
        # Render the text in the colour blue with a white background
        self.rendered_text = self.font.render(self.content, True, BLUE, WHITE)
        # Create width with a boarder of 10 around the text
        self.width = self.rendered_text.get_width() + 10
        # Create height with a boarder of 10 around the text
        self.height = self.rendered_text.get_height() + 10
        # Call the constructor method of the block class to get the screen to display to, the coordinates to display at
        # And the width and height of the text block
        super().__init__(screen, x, y , self.width , self.height)

    # Function:     Text block update method
    # Description:  Draws the text block to the screen (to be called each frame)
    # Inputs:       None
    # Outputs:      None
    def update(self):
        # Call the base update to draw the block
        super().update()
        # Draw the text on top of the block, offset by a small amount creating a border around the text
        self.game_window.blit(self.rendered_text, (self.rect.x + 5, self.rect.y + 5))

    # Function:     text_change
    # Description:  Changes the text shown in the text block
    # Inputs:       New text to replace the old text
    # Outputs:      None
    def text_change(self , new_content):
        # Render the text in the colour blue with a white background
        self.rendered_text = self.font.render(new_content, True, BLUE, WHITE)
        # Create width with a boarder of 10 around the text
        self.width = self.rendered_text.get_width() + 10
        # Create height with a boarder of 10 around the text
        self.height = self.rendered_text.get_height() + 10
        # Create new surface with the new width and height TODO
        self.image = pygame.Surface((self.width, self.height))

# Class:            Falling block
# Description:      Manages blocks that are affected by gravity

class falling_block(text_block):
    # Class variables
    # Group of sprites used in the game
    game_sprites = pygame.sprite.Group()
    # Flag to check if a city is currently grabbed
    grabbed = False
    # Flag to check if the user is currently pressing down left click
    clicking = False
    # Flag to check if a city is being dragged by the user
    dragging = False
    # Coordinates of the guessed city
    # Done as a class variable so that only one city can be guessed at a time TODO
    xcoord = 0
    ycoord = 0
    # Coordinates of the actual location of the city
    destx = 0
    desty = 0

    # Function:     Constructor method
    # Description:  Initialises the movement control for the falling block
    # Inputs:       screen to draw to, initial position of falling block, text to display on falling block,
    #               map location of the city on the falling block, instance of the game parameters
    # Outputs:      None
    def __init__(self, screen , x , y , content , destinationx , destinationy , game_control):
        # Get the screen to display to, text to display and font from the text block class
        super().__init__(screen, x, y, content , FONT_CITY)
        # Add the falling block to the game_sprites sprite group
        falling_block.game_sprites.add(self)
        # Create the coordinates for the green circle to be placed to show the actual location of the city
        self.destinationx = destinationx + SECT_MAP_X - CIRCLE_WIDTH_OFFSET
        self.destinationy = 700 - destinationy - CIRCLE_HEIGHT_OFFSET
        # Flag to check if the city needs removing from the screen
        self.removed = False
        # The velocity downwards that the city will move - acting as gravity
        self.velocity = -1
        # Create a link to the game_control class to access the data and stats in the game TODO
        self.current_game = game_control

    # Function:     Falling block update method
    # Description:  Updates the location of the falling block and draws it
    # Inputs:       None
    # Outputs:      None
    def update(self):
        # Get the coordinates of the mouse pointer
        m_x , m_y = pygame.mouse.get_pos()

        # Check if the user is currently dragging a city
        if self.dragging:
            # Check if the user is clicking
            if falling_block.clicking:
                # This is happening when the block is being dragged around by the user
                # Set the velocity to zero, so the city stops falling
                self.velocity = 0
                # Move the city to the coordinates of the mouse
                # As this update happens each frame of the game, the city will be dragged by the mouse
                self.rect.x = m_x
                self.rect.y = m_y
            else:
                # Dragging will be set to False, as this is triggered when the user has let go of a city
                self.dragging = False
                # A city is no longer grabbed
                # Set grabbed to False
                falling_block.grabbed = False
                # Reset the velocity to -1, so that the cities will begin falling again
                self.velocity = -1
                # Check if the city has been dragged onto the map
                if m_x >= SECT_MAP_X:
                    # Remove the city from the screen TODO
                    falling_block.game_sprites.remove(self)
                    # Set the removed flag to True so that this city will not be checked for collision
                    self.removed = True

                    # Call distance_calculation to calculate the distance between the coordinates of the
                    # Guess and the coordinates of the actual city
                    distance = self.current_game.distance_calculation(self.destinationx , self.destinationy , m_x , m_y)
                    # Call update score to subtract the distance away from the users kilometres remaining and to add
                    # a block to the blocks placed
                    self.current_game.update_score(distance)

                    # Check if the city placed circles exist yet - to avoid errors
                    if block_placed.circles != None:
                        # Remove the circles and line from the screen, so that only one set of circles is shown at a time
                        block_placed.circles.remove()

                    # Create TODO
                    block_placed.circles = block_placed(self.game_window , m_x , m_y , self.destinationx , self.destinationy , self.content , distance)


        else:
            # This means that a city is not being dragged
            # Move the city down - as this is called each game frame the city is not being dragged, the city will fall
            self.rect.y = self.rect.y - self.velocity
            # Calculate the x coordinate of the right of the block
            self.full_width = self.rect.x + self.width
            # Calculate the y coordinate of the bottom of the block
            self.full_height = self.rect.y + self.height

            # Check if the user is clicking on a falling city
            # This is done by checking the user is clicking within the city, while no other cities are currently grabbed
            if falling_block.clicking == True and m_x >= self.rect.x and m_x <= self.full_width and m_y >= self.rect.y and m_y <= self.full_height and falling_block.grabbed == False:
                # Set the velocity to zero - so the city stops falling
                self.velocity = 0
                # Move the city to the coordinates of the mouse
                self.rect.x = m_x
                self.rect.y = m_y
                # Change the dragging flag to True - as the user is now dragging a city
                self.dragging = True
                # Change the grabbed flag to True - as a city is now grabbed
                falling_block.grabbed = True
                # Change the coordinates in the class variable to the coordinates of the mouse
                # This is so that if the city is dropped, the coordinates of where it is dropped will be stored
                self.xcoord = m_x
                self.ycoord = m_y
                # This is the coordinates of the actual location of the city
                self.destx = self.destinationx
                self.desty = self.destinationy
            # Check if city is not being grabbed
            else:
                # Check if the bottom of the city has reach the bottom of the well
                if self.full_height == SECT_DROP_BASE:
                    # Set velocity to zero - so the city stops falling
                    self.velocity = 0
                # Check if the bottom of the city is bellow the bottom of the well
                if self.full_height > SECT_DROP_BASE:
                    # Set velocity to zero - so the city stops falling
                    self.velocity = 0
                    # Move the city up slightly so that it is on the bottom of the well
                    self.rect.y = SECT_DROP_BASE - self.height
                # Check if the city is partially in the map and partially in the well
                if self.full_width >= SECT_MAP_X and self.rect.x < SECT_MAP_X:
                    # Move the city to the right edge of the map
                    # This is so that the city cannot hang off the edge of the well
                    self.rect.x = SECT_MAP_X - self.width

                # Check if the city is above the top of the well
                if self.rect.y < SECT_DROP_Y:
                    # Move the city to the top of the well
                    # This is to prevent users from placing cities above the well, giving them extra time
                    self.rect.y = SECT_DROP_Y

        # Check if the city has not been removed
        if self.removed == False:
            # Remove the city from game sprites, so that it is no longer displayed
            falling_block.game_sprites.remove(self)
            # Flag to indicate whether the city is colliding with another block
            hit = False
            # Loop through the sprites in the game_sprites class
            for sprite in falling_block.game_sprites:
                # Check if any of the other cities are in collision with this city
                if pygame.sprite.collide_rect(self , sprite):
                    # Check whether the other city is on top of this city TODO
                    if sprite.rect.y > self.rect.y:
                        # Block landed on another block
                        # Set velocity to zero so that the city stops falling
                        self.velocity = 0
                        # Set hit flag to True - as the cities are in collision
                        hit = True
                        # Check if the blocks have reached the top of the well
                        if self.grabbed == False and self.rect.y <= SECT_DROP_Y + 5:
                            # Set the mode to game over
                            # This will trigger the game to go into the game over screen in the next frame
                            game_control.mode = "gameover"
                # Check if the cities are not colliding
                else:
                    # Check if the cities are not already colliding with each other from previous frames TODO
                    if hit == False:
                        # Set velocity to -1 so that the city will continue to fall again
                        self.velocity = -1

            # Add the city back to the sprite group so it will be displayed again TODO
            falling_block.game_sprites.add(self)
        # Call the super update so that the block class' super update is called and the city is displayed
        super().update()

# Class:            Image block
# Description:      Manages on-screen sprites that require an image to be displayed
class image_block(block):
    # Function:     Image block constructor method
    # Description:  Initialises the image to be displayed
    # Inputs:       The screen to draw to, the position of the block, the path of the image
    #               and the sprite list for it to be added to
    # Outputs:      None
    def __init__(self, screen , x, y , path , update_list):
        # The path of the image
        self.path = path
        # Sprite group which the image block will be added to
        self.update_list = update_list
        # The picture that will be placed onto the rectangle
        self.picture = pygame.image.load(self.path)
        # Call the super constructor method to get the screen to display to and the coordinates to place the image TODO
        super().__init__(screen , x, y , 0 , 0)
        # Add the image block to the sprite group
        self.update_list.add(self)

    # Function:     Image block update method
    # Description:  Draws the block with the image displayed onto it
    # Inputs:       None
    # Outputs:      None
    def update(self):
        # Display the rectangle with the image displayed on top
        self.game_window.blit(self.picture, (self.rect.x, self.rect.y))

    # Function:     change_image
    # Description:  Allows for a new image to replace the current image displayed
    # Inputs:       A path for the new image
    # Outputs:      None
    def change_image(self, new_path):
        # Change the picture to the new image TODO
        self.picture = pygame.image.load(new_path)

    # Function:     remove
    # Description:  Removes the image block from its sprite group and stops it from being displayed
    # Inputs:       None
    # Outputs:      None
    def remove(self):
        # Remove the image block from the update list, making it stop displaying to the screen
        self.update_list.remove(self)

# Class:            Block Placed
# Description:      Manages the dropped city on the map showing the distance between the guess and the real position
class block_placed():
    # Class variables
    # TODO
    circles = None

    # Function:     Constructor method
    # Description:  Creates the two circles of the guess and where the city's real location is, creates
    #               a line between them and creates a box with the distance away the guess was
    # Inputs:       The screen to draw to, the positions of both circles, the name of the city guess for
    #               and the kilometres away the guess was
    # Outputs:      None
    def __init__(self , screen , m_x , m_y , destinationx , destinationy , city_name , km_away):
        # The screen to display to
        self.game_window = screen
        # The coordinates that the city was dropped
        self.dropped_x = m_x
        self.dropped_y = m_y
        # The coordinates of the actual location of the city
        self.destinationx = destinationx
        self.destinationy = destinationy
        # Create a red circle where the user guesses
        self.red_circle = image_block(self.game_window, self.dropped_x, self.dropped_y, os.path.join('sprites', 'red_circle.png'), falling_block.game_sprites)
        # Create a green circle where the actual location of the city is
        self.green_circle = image_block(self.game_window, self.destinationx, self.destinationy, os.path.join('sprites', 'green_circle.png'), falling_block.game_sprites)
        # The name of the city that the user was trying to guess
        self.city = city_name
        # The distance the guess was away from the actual location of the city
        self.km = km_away
        # Create a box with the name of the city and how far away the guess was from it
        self.km_box = text_block(self.game_window , SECT_MAP_X , 5 , (self.city + ": " + str(self.km) + "km"), FONT_STATS)

    # Function:     Block placed update method
    # Description:  updates the line between the circles and the box containing the distance between them
    # Inputs:       None
    # Outputs:      None
    def update(self):
            # Create a line inbetween the circles, starting and ending in the centre of each circle
            self.line = pygame.draw.line(self.game_window , BLACK , (self.dropped_x + CIRCLE_WIDTH_OFFSET , self.dropped_y + CIRCLE_HEIGHT_OFFSET) , (self.destinationx + CIRCLE_WIDTH_OFFSET , self.destinationy + CIRCLE_HEIGHT_OFFSET) , 3)
            # Display the box with the city name and distance away
            self.km_box.update()

    # Function:     remove
    # Description:  Removes the circles from their sprite list using image block's remove function
    # Inputs:       None
    # Outputs:      None
    def remove(self):
        # Stop the circles from being displayed
        self.red_circle.remove()
        self.green_circle.remove()





