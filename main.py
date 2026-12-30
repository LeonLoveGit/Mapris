# Module:           Main
# Description:      Controls the whole application

import random
from admin import *
from database import *
from sprites import *
from game_over import *


# Function:     initialise_screen
# Description:  Creates and initialises the pygame window
# Inputs:       None
# Outputs:      None
def initialise_screen():
    global game_window , game_clock
    # Set up the pygame system
    pygame.init()
    # Create the main window with a fixed size, used for Menu and the game
    game_window = pygame.display.set_mode((GAME_WINDOW_WIDTH, GAME_WINDOW_HEIGHT))
    # Name the window "Mapris"
    pygame.display.set_caption("Mapris")
    # Hide the mouse pointer, as a new one will be created
    pygame.mouse.set_visible(False)
    game_clock = pygame.time.Clock()

# Function:     initialise_data
# Description:  Creates and initialises all the data and sprites groups
# Inputs:       None
# Outputs:      None
def initialise_data():
    global link , background_game , background_how_to_play , background_change_lang , menu_buttons , current_cities , language_buttons , current_text , current_game
    # Create a link to the database
    link = dbinterface()
    # Create game control object and set current language to English
    current_game = game_control()
    # Create empty city list then populate it
    current_cities = []
    refresh_city_list()
    # Create the sprite groups for all the different screens
    background_game = pygame.sprite.Group()
    background_how_to_play = pygame.sprite.Group()
    background_change_lang = pygame.sprite.Group()
    menu_buttons = pygame.sprite.Group()
    language_buttons = pygame.sprite.Group()

# Function:     initialise_graphics
# Description:  Creates and initialises all the sprites
# Inputs:       None
# Outputs:      None
def initialise_graphics():
    global map , htp_drop , htp_pick , htp_score , htp_km ,  play_button, how_to_play, admin_button, lang_button , mousepointer, rules, back, uk, spain, km_remaining, dropped_blocks , menu_background , germany , poland , china
    # Graphics for the menu screen
    # Create background for the menu screen
    menu_background = image_block(game_window , 0 , 0 , os.path.join('sprites', 'menu_background.png') , menu_buttons)
    # Create play button on the menu screen
    play_button = text_block(game_window, PLAY_X, PLAY_Y, "PLAY", FONT_BUTTON)
    # Create how-to-play button on the menu screen
    how_to_play = text_block(game_window, HTP_X, HTP_Y, "HOW TO PLAY", FONT_BUTTON)
    # Create content management button on the menu screen
    admin_button = image_block(game_window, ADMIN_X, ADMIN_Y, os.path.join('sprites', 'SettingsIcon.png'), menu_buttons)
    # Create change language button on the menu screen
    lang_button = image_block(game_window, LANG_X, LANG_Y, os.path.join('sprites', 'UK.png'), menu_buttons)

    # Graphics for the game screen
    # Create the map image used in the game screen
    map = image_block(game_window, SECT_MAP_X , SECT_MAP_Y , os.path.join('sprites', 'EuropeMap.png'), background_game)
    # Create the line at the top of the well in the game screen
    block_line = image_block(game_window, SECT_DROP_X , SECT_DROP_Y - LINE_OFFSET , os.path.join('sprites', 'block_line.png'), background_game)
    # Create the box for the users distance remaining in the game screen
    km_remaining = text_block(game_window, STATS_X , STATS_KM_REMAINING_Y , ("km remaining: " + str(current_game.remaining_km)), FONT_STATS)
    # Create the box for the users dropped cities in the game screen
    dropped_blocks = text_block(game_window, STATS_X, STATS_DROPPED_Y, ("dropped blocks: " + str(current_game.dropped_blocks)), FONT_STATS)

    # Buttons for change language screen
    # Create the "change language to English" button
    uk = image_block(game_window, UK_X, UK_Y, os.path.join('sprites', 'UK.png'), language_buttons)
    # Create the "change language to Spanish" button
    spain = image_block(game_window, SPAIN_X, SPAIN_Y, os.path.join('sprites', 'spain.png'), language_buttons)
    # Create the "change language to German" button
    germany = image_block(game_window, GERMANY_X, GERMANY_Y, os.path.join('sprites', 'germany.png'), language_buttons)
    # Create the "change language to Polish" button
    poland = image_block(game_window, POLAND_X, POLAND_Y, os.path.join('sprites', 'poland.jpg'), language_buttons)
    # Create the "change language to Chinese" button
    china = image_block(game_window, CHINA_X, CHINA_Y, os.path.join('sprites', 'china.png'), language_buttons)

    # How-to-play graphics
    # Create the background for the how-to-play screen
    htp_background = image_block(game_window, 0, 0, os.path.join('sprites', 'instructions_background.png'), background_how_to_play)
    # Create the "pick a city" text block for the how-to-play screen
    htp_pick = text_block(game_window, 70, 275 , "Pick up a city" , FONT_MEDIUM)
    background_how_to_play.add(htp_pick)
    # Create the "drop city here" text block for the how-to-play screen
    htp_drop = text_block(game_window, 600, 600, "Drop it on the map", FONT_MEDIUM)
    background_how_to_play.add(htp_drop)
    # Create the "pick a city" text block for the how-to-play screen
    htp_score = text_block(game_window, 630, 10, "This is how far off you were", FONT_MEDIUM)
    background_how_to_play.add(htp_score)
    # Create the "Kilometeres remaining" text block for the how-to-play screen
    htp_km = text_block(game_window, 100, 10, "Keep this above zero", FONT_MEDIUM)
    background_how_to_play.add(htp_km)

    # Create back button for both change language and how-to-play screens
    back = text_block(game_window, BACK_X, BACK_Y, "Back", FONT_BUTTON)

    # Create and initialise the game's own crosshair, which replaces the mouse pointer
    mousepointer = pointer(0, 0, game_window)

    # Display all the text in the currently selected language
    refresh_text()
    # Load all cities in the currently selected language
    refresh_city_list()

# Function:     draw_game_screen
# Description:  Draws the game screen - called every frame while in the game screen
# Inputs:       None
# Outputs:      None
def draw_game_screen():
    # Start with blank white screen
    game_window.fill(WHITE)
    # Get the coordinates of the mouse pointer
    game_control.m_x, game_control.m_y = pygame.mouse.get_pos()

    # Check if there has been a city dropped onto the map
    if current_game.change:
        # Update the kilometres remaining
        km_remaining.text_change(dbinterface.current_text[2] + " " + str(current_game.remaining_km))
        # Update the blocks dropped
        dropped_blocks.text_change(dbinterface.current_text[3] + " " + str(current_game.dropped_blocks))

    # Display the sprites that make up the background of the game screen
    background_game.update()
    # Check if the city placement graphics are being displayed
    if block_placed.circles != None:
        # Display the circles for the guess, actual city and the line between them
        block_placed.circles.update()
    # Display all the city block sprites on top of the background
    falling_block.game_sprites.update()

    # Display the current game status
    km_remaining.update()
    dropped_blocks.update()

    # Move and display the crosshair to the position of the mouse pointer
    mousepointer.update()

    # Draw this newly created frame to the screen
    pygame.display.flip()

    # Check for game over
    if current_game.game_over:
        game_control.mode = "gameover"

# Function:     draw_menu_screen
# Description:  Draws the menu screen - called every frame while in the menu screen
# Inputs:       None
# Outputs:      None
def draw_menu_screen():
    # Start with blank white screen
    game_window.fill(WHITE)
    # Get current mouse coordinates
    game_control.m_x, game_control.m_y = pygame.mouse.get_pos()
    # Draw background and buttons to the screen
    menu_buttons.update()
    play_button.update()
    how_to_play.update()
    # Move and display the crosshair to the position of the mouse pointer
    mousepointer.update()

    # Check if the mouse is currently being clicked
    if falling_block.clicking:
        # Check if mouse is clicked within the play button rectangle
        if game_control.m_x > PLAY_X and game_control.m_x < (PLAY_X + play_button.width) and game_control.m_y > PLAY_Y and game_control.m_y < (PLAY_Y + play_button.height):
            current_game.start_game()
            game_control.mode = "start"
        # Check if mouse is clicked within the How-to-Play button rectangle
        if game_control.m_x > HTP_X and game_control.m_x < (HTP_X + how_to_play.width) and game_control.m_y > HTP_Y and game_control.m_y < (HTP_Y + how_to_play.height):
            game_control.mode = "how-to-play"
        # Check if mouse is clicked within the Content Management button rectangle
        if game_control.m_x > ADMIN_X and game_control.m_x < (ADMIN_X + admin_button.picture.get_width()) and game_control.m_y > ADMIN_Y and game_control.m_y < (ADMIN_Y + admin_button.picture.get_height()):
            falling_block.clicking = False
            game_control.mode = "admin"
        # Check if mouse is clicked within the Change Language button rectangle
        if game_control.m_x > LANG_X and game_control.m_x < (LANG_X + lang_button.picture.get_width()) and game_control.m_y > LANG_Y and game_control.m_y < (LANG_Y + lang_button.picture.get_height()):
            falling_block.clicking = False
            game_control.mode = "language"

    # Draw this newly created frame to the screen
    pygame.display.flip()

# Function:     draw_htp_screen
# Description:  Draws the how-to-play screen - called every frame while in the how-to-play screen
# Inputs:       None
# Outputs:      None
def draw_htp_screen():
    # Start with blank white screen
    game_window.fill(WHITE)
    # Get the current mouse coordinates
    game_control.m_x, game_control.m_y = pygame.mouse.get_pos()
    # Display the background of the how-to-play screen
    background_how_to_play.update()
    # Draw the back button on top of the background
    back.update()
    # Move and display the crosshair to the position of the mouse pointer
    mousepointer.update()

    # Check if mouse is clicked within the back button rectangle
    if falling_block.clicking and game_control.m_x > BACK_X and game_control.m_x < (BACK_X + back.width) and game_control.m_y > BACK_Y and game_control.m_y < (BACK_Y + back.height):
        game_control.mode = "menu"

    # Draw this newly created frame to the screen
    pygame.display.flip()


# Function:     draw_change_language_screen
# Description:  Draws the change language screen - called every frame while in the change language screen
# Inputs:       None
# Outputs:      None
def draw_change_language_screen():
    global lang_button
    # Start with blank white screen
    game_window.fill(WHITE)
    # Get the current mouse coordinates
    game_control.m_x, game_control.m_y = pygame.mouse.get_pos()
    # Draw the back button
    back.update()
    # Draw the language buttons
    language_buttons.update()
    # Move and display the crosshair to the position of the mouse pointer
    mousepointer.update()

    # Check if the mouse is currently being clicked
    if falling_block.clicking:
        # Check if mouse is clicked within the "change to English" button
        if game_control.m_x > UK_X and game_control.m_x < (UK_X + uk.picture.get_width()) and game_control.m_y > UK_Y and game_control.m_y < (UK_Y + uk.picture.get_height()) and game_control.language != ENGLISH:
            # Go back to menu and switch to English
            lang_button.change_image(os.path.join('sprites', 'UK.png'))
            game_control.language = ENGLISH
            game_control.mode = "menu"
            refresh_text()
            refresh_city_list()
        # Check if mouse is clicked within the "change to Spanish" button
        if game_control.m_x > SPAIN_X and game_control.m_x < (SPAIN_X + spain.picture.get_width()) and game_control.m_y > SPAIN_Y and game_control.m_y < (SPAIN_Y + spain.picture.get_height()) and game_control.language != SPANISH:
            # Go back to menu and switch to Spanish
            lang_button.change_image(os.path.join('sprites', 'spain.png'))
            game_control.language = SPANISH
            game_control.mode = "menu"
            refresh_text()
            refresh_city_list()
        # Check if mouse is clicked within the "change to German" button
        if game_control.m_x > GERMANY_X and game_control.m_x < (GERMANY_X + germany.picture.get_width()) and game_control.m_y > GERMANY_Y and game_control.m_y < (GERMANY_Y + germany.picture.get_height()) and game_control.language != GERMAN:
            # Go back to menu and switch to German
            lang_button.change_image(os.path.join('sprites', 'Germany.png'))
            game_control.language = GERMAN
            game_control.mode = "menu"
            refresh_text()
            refresh_city_list()
        # Check if mouse is clicked within the "change to Polish" button
        if game_control.m_x > POLAND_X and game_control.m_x < (POLAND_X + poland.picture.get_width()) and game_control.m_y > POLAND_Y and game_control.m_y < (POLAND_Y + poland.picture.get_height()) and game_control.language != POLISH:
            # Go back to menu and switch to Polish
            lang_button.change_image(os.path.join('sprites', 'poland.jpg'))
            game_control.language = POLISH
            game_control.mode = "menu"
            refresh_text()
            refresh_city_list()
        # Check if mouse is clicked within the "change to Chinese" button
        if game_control.m_x > CHINA_X and game_control.m_x < (CHINA_X + china.picture.get_width()) and game_control.m_y > CHINA_Y and game_control.m_y < (CHINA_Y + china.picture.get_height()) and game_control.language != CHINESE:
            # Go back to menu and switch to Chinese
            lang_button.change_image(os.path.join('sprites', 'china.png'))
            game_control.language = CHINESE
            game_control.mode = "menu"
            refresh_text()
            refresh_city_list()

        # Check if mouse is clicked within the back button rectangle
        if game_control.m_x > BACK_X and game_control.m_x < (BACK_X + back.width) and game_control.m_y > BACK_Y and game_control.m_y < (BACK_Y + back.height):
            game_control.mode = "menu"

    # Draw this newly created frame to the screen
    pygame.display.flip()

# Function:     refresh_text
# Description:  Updates all onscreen text to be in the currently selected language
# Inputs:       None
# Outputs:      None
def refresh_text():
    # Clear old list of screen texts
    dbinterface.current_text.clear()
    # Load all screen text in every language
    link.load_text()

    # Create a list of the screen text in the current language
    for row in link.alltext:
        if row[1] == game_control.language:
            dbinterface.current_text.append(row[2])

    # Update each on-screen block to have its text in the currently selected language
    play_button.text_change(dbinterface.current_text[0])
    how_to_play.text_change(dbinterface.current_text[1])
    km_remaining.text_change(dbinterface.current_text[2] + " " + str(current_game.remaining_km))
    dropped_blocks.text_change(dbinterface.current_text[3] + " " + str(current_game.dropped_blocks))
    back.text_change(dbinterface.current_text[4])
    htp_pick.text_change(link.current_text[12])
    htp_drop.text_change(link.current_text[13])
    htp_score.text_change(link.current_text[14])
    htp_km.text_change(link.current_text[15])

# Function:     refresh_city_list
# Description:  Updates all city names to be in the currently selected language
# Inputs:       None
# Outputs:      None
def refresh_city_list():
    global current_cities
    # Clear old list of city names
    current_cities.clear()
    # Load all city names into a list
    link.load_cities()

    # Create a list with only city names in currently selected language
    for row in link.allcities:
        if row[4] == game_control.language:
            current_cities.append([row[3], row[1], row[2]])

# Function:     falling_block_creation
# Description:  Creates new cities at defined intervals
# Inputs:       None
# Outputs:      None
def falling_block_creation():
    global current_cities
    # Check that the interval between dropping cities has passed
    if pygame.time.get_ticks() - current_game.drop_previous >= current_game.drop_interval:
        # Get a random X coordinate within the well to drop the city
        spawn_location = random.randint(SECT_DROP_X , SECT_DROP_SPAWN_WIDTH)
        # Choose a random city to drop from the list of cities in the current language
        random_num = random.randint(0, len(current_cities))
        name = current_cities[random_num - 1]
        # There may be cities in the database that don't have a name in every language
        # This means that the random choice of city may have a blank name
        # So check if the name is not blank
        # If the name is blank, then a city will not be created this frame, but will try again next frame
        if name[0] != '':
            # Create the city at the random x coordinate at the top of the well
            block1 = falling_block(game_window , spawn_location, SECT_DROP_Y , name[0] , name[1] , name[2] , current_game)
            # Update game status to show another city has dropped
            current_game.block_dropped()
            # Reset the interval timer so the next city will drop after the next interval has elapsed
            current_game.drop_previous = pygame.time.get_ticks()


# Function:     main
# Description:  Main game loop
# Inputs:       None
# Outputs:      None
def main():
    # Initialise all game data for application start up
    initialise_screen()
    initialise_data()
    initialise_graphics()
    # Flag to indicate application is still running
    running = True

    while running:
        # Set the frame rate
        game_clock.tick(FPS)
        # Go through all pending application events
        for event in pygame.event.get():
            # Check for the window being closed
            if event.type == pygame.QUIT:
                running = False
            # Check for the mouse button being pressed down
            if event.type == pygame.MOUSEBUTTONDOWN:
                falling_block.clicking = True
            # Check for the mouse button being released
            if event.type == pygame.MOUSEBUTTONUP:
                falling_block.clicking = False

        # Check if the user is in the menu screen
        if game_control.mode == "menu":
            draw_menu_screen()
        # Check if the user is in the how-to-play screen
        elif game_control.mode == "how-to-play":
            draw_htp_screen()
        # Check if the user is in the content management screen
        elif game_control.mode == "admin":
            game_control.mode = "inadmin"
            # Create a tkinter window for the content management screen
            admin_window = admin()
            # Pass control over to the tkinter window
            admin_window.show()
            # Tkinter window has been closed
            # Refresh list of cities in current language to take changes made in the content management screen into account
            refresh_city_list()
            # Go back to the menu screen
            game_control.mode = "menu"
        # Check if the user is in the change language screen
        elif game_control.mode == "language":
            draw_change_language_screen()
        # Check if the user is in the game over screen
        elif game_control.mode == "gameover":
            # Draw the game screen one more time to ensure the content is all up to date
            draw_game_screen()
            game_control.mode = "ingameover"
            # Create a tkinter window for the game over screen
            tkgameover_window = tkgameover(current_game.dropped_blocks)
            # Pass control over to the tkinter window
            tkgameover_window.show()
            # Tkinter window has been closed
            # Go back to the menu screen
            game_control.mode = "menu"

            # Clear data from previous game
            # Check if there is placed city data being shown
            if block_placed.circles != None:
                # Remove any placed city data
                block_placed.circles.remove()
                block_placed.circles = None
            # Initialise all data for a  new game
            current_game.start_game()
            falling_block.game_sprites.empty()

        # Check if the user is in the game screen
        elif game_control.mode == "start":
            # Create a falling city if it is needed
            falling_block_creation()
            # Update the screen
            draw_game_screen()

    # User has closed the screen, so close pygame neatly
    pygame.quit()

# Call main to start the application
if __name__ == "__main__":
    main()