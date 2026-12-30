# Module:       constants
# Description:  Constant values used throughout the program

# Colours
WHITE = (255 , 255 , 255)
BLACK = (0 , 0 , 0)
BLUE = (0 , 0 , 255)

# Overall game parameters
GAME_WINDOW_WIDTH = 1079    # Width of the game window
GAME_WINDOW_HEIGHT = 700    # Height of the game window
FPS = 30                    # Frames per second that the game will run at

# Button positions used on multiple screens
BACK_X = 100        # Back button X coordinate
BACK_Y = 600        # Back button Y coordinate

# Button positions on menu screen
PLAY_X = 300        # Play button X coordinate
PLAY_Y = 100        # Play button Y coordinate

HTP_X = 300         # How-to-Play button X coordinate
HTP_Y = 200         # How-to-Play button Y coordinate

ADMIN_X = 150       # Content Management button X coordinate
ADMIN_Y = 500       # Content Management button Y coordinate

LANG_X = 800        # Change Language button X coordinate
LANG_Y = 500        # Change Language button Y coordinate

# Game screen positions
SECT_MAP_X = 257            # Game screen map section X coordinate
SECT_MAP_Y = 0              # Game screen map section Y coordinate
SECT_DROP_X = 0             # Game screen well section X coordinate of drop zone
SECT_DROP_Y = 250           # Game screen well section Y coordinate of drop zone
SECT_DROP_SPAWN_WIDTH = 150 # Game screen well section max X coordinate that cities will spawn at
SECT_DROP_BASE = 700        # Game screen well section Y coordinate of base (Where city blocks land)
LINE_OFFSET = 28            # Game screen well section height of the drop zone line
STATS_X = 10                # Game screen stats section X coordinate
STATS_KM_REMAINING_Y = 20   # Game screen stats section kilometres remaining Y coordinate
STATS_DROPPED_Y = 100       # Game screen stats section dropped blocks Y coordinate

# Content Management constants
MAP_STARTX = 657            # Content management map section X coordinate
MAP_WIDTH = 825             # Content management width of the map (used for coordinate validation)
MAP_HEIGHT = 700            # Content management height of the map (used for coordinate validation)

# Scale factor to convert pixels to kilometres
SCALE_PX_KM = 6.06

# City Identification Circles
CIRCLE_WIDTH_OFFSET = 7         # Offset from left of the circle to the centre
CIRCLE_HEIGHT_OFFSET = 7        # Offset from top of the circle to the centre

# Change Language constants
UK_X = 100                      # Position of the British flag X coordinate
UK_Y = 200                      # Position of the British flag Y coordinate

SPAIN_X = 400                   # Position of the Spanish flag X coordinate
SPAIN_Y = 200                   # Position of the Spanish flag Y coordinate

GERMANY_X = 700                 # Position of the German flag X coordinate
GERMANY_Y = 200                 # Position of the German flag Y coordinate

POLAND_X = 200                  # Position of the Polish flag X coordinate
POLAND_Y = 400                  # Position of the Polish flag Y coordinate

CHINA_X = 600                   # Position of the Chinese flag X coordinate
CHINA_Y = 400                   # Position of the Chinese flag Y coordinate

# Font Sizes
FONT_BUTTON = 50                # Font size for text on buttons
FONT_CITY = 20                  # Font size for text on in-game city blocks
FONT_STATS = 20                 # Font size for text on in-game stats labels
FONT_LARGE = 60                 # Font size for large text
FONT_MEDIUM = 30                # Font size for medium text

# Language identifiers
ENGLISH = 1
SPANISH = 2
GERMAN = 3
CHINESE = 4
POLISH = 5

# Content Management screen positions
MESSAGE_X = 30              # Content management message X coordinate
MESSAGE_Y = 10              # Content management message Y coordinate
DROP_DOWN_X = 400           # Content management drop down menu X coordinate
DROP_DOWN_Y = 40            # Content management drop down menu Y coordinate
# Positions of labels on content management screen
ENTER_CITY_X = 30           # Enter city label X coordinate
ENTER_CITY_Y = 40           # Enter city label Y coordinate
ENTER_X_CORD_X = 30         # Enter X coordinate label X coordinate
ENTER_X_CORD_Y = 80         # Enter X coordinate label Y coordinate
ENTER_Y_CORD_X = 30         # Enter Y coordinate label X coordinate
ENTER_Y_CORD_Y = 120        # Enter Y coordinate label Y coordinate
# Positions of entry boxes on the content management screen
CITY_ENTRY_X = 150          # City entry box X coordinate
CITY_ENTRY_Y = 40           # City entry box Y coordinate
X_COORD_ENTRY_X = 150       # X coordinate entry box X coordinate
X_COORD_ENTRY_Y = 80        # X coordinate entry box Y coordinate
Y_COORD_ENTRY_X = 150       # Y coordinate entry box X coordinate
Y_COORD_ENTRY_Y = 120       # Y coordinate entry box Y coordinate
# Positions of buttons on the content management screen
ADD_BUTTON_X = 400          # Add button X coordinate
ADD_BUTTON_Y = 120          # Add button Y coordinate
DELETE_BUTTON_X = 50        # Delete button X coordinate
DELETE_BUTTON_Y = 650       # Delete button Y coordinate
EDIT_BUTTON_X = 150         # Edit button X coordinate
EDIT_BUTTON_Y = 650         # Edit button Y coordinate
EXIT_BUTTON_X = 575         # Exit button X coordinate
EXIT_BUTTON_Y =650          # Exit button Y coordinate


