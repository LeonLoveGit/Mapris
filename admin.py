# Module:           Admin
# Description:      Controls the content management screen

import tkinter as tk
from tkinter import ttk
from database import *
from constants import *
from tkinter import messagebox


# Class:            Admin
# Description:      Manages the content management screen
class admin:

    # Function:     Admin constructor method
    # Description:  Initialises the buttons, entry boxes, text, table and map on the content management screen
    # Inputs:       None
    # Outputs:      None
    def __init__(self):

        # Flag to show if the content management screen is in editing mode
        # Editing mode enables the user to make changes to city names and coordinates in the table
        self.editing = False

        # Create a link to the database
        self.admin_link = dbinterface()
        self.root = tk.Tk()
        #Create the screen with a width of 1500 and a height of 700
        self.root.geometry("1500x700")
        self.root.minsize(1500 , 700)
        self.root.maxsize(1500 , 700)

        # Redirect the event of clicking the x button in the top right to the xpressed subroutine
        # This will mean that the x button will not shut the window
        self.root.protocol('WM_DELETE_WINDOW' , self.xpressed)

        # Create message for when a city is added
        self.adding_message = tk.Message(self.root , text="", width=160)
        self.adding_message.place(x = MESSAGE_X , y = MESSAGE_Y)
        self.adding_message.config(padx=0)

        # Create a label for the "enter city"
        self.enter_city = tk.Label(self.root , text = "Enter City Name:")
        self.enter_city.place(x=ENTER_CITY_X , y = ENTER_CITY_Y)

        # Create a box for the user to enter in a city
        self.city_entry = tk.Entry(self.root , text = "")
        self.city_entry.place(x=CITY_ENTRY_X, y=CITY_ENTRY_Y , width = 200 , height = 25)

        # TODO
        self.clicked = tk.StringVar()
        # An emty list that will be filled with the names of the languages that the game will run in
        self.langlist = []
        # Loop through the languages
        for row in self.admin_link.alllanguages:
            # Add each language to the list of languages
            # This will be used for the dropdown list of languages
            self.langlist.append(row[1])
        # Set the dropdown list to preselect the first language, which is English
        self.clicked.set(self.langlist[0])

        # Create dropdown list of all languages
        self.languagedown = tk.OptionMenu(self.root , self.clicked , *self.langlist , command=self.language_select)
        self.languagedown.place(x=DROP_DOWN_X , y=DROP_DOWN_Y ,width=100 , height=25)

        # Create a label for the "enter X coordinate"
        self.enter_x_coord = tk.Label(self.root, text="Enter X-Coordinate:")
        self.enter_x_coord.place(x=ENTER_X_CORD_X, y=ENTER_X_CORD_Y)
        # Make the background of the label yellow
        self.enter_x_coord.config(bg="yellow", padx=0)

        # Create a box for the user to enter the cities X coordinate
        self.x_coord_entry = tk.Entry(self.root , text="")
        self.x_coord_entry.place(x=X_COORD_ENTRY_X, y=X_COORD_ENTRY_Y, width=200, height=25)

        # Create a label for the "enter Y coordinate"
        self.enter_y_coord = tk.Label(self.root, text="Enter Y-coordinate:")
        self.enter_y_coord.place(x=ENTER_Y_CORD_X, y=ENTER_Y_CORD_Y)
        # Make the background of the label red
        self.enter_y_coord.config(bg="red", padx=0)

        # Create a box for the user to enter the cities Y coordinate
        self.y_coord_entry = tk.Entry(self.root , text="")
        self.y_coord_entry.place(x=Y_COORD_ENTRY_X, y=Y_COORD_ENTRY_Y, width=200, height=25)

        # Create an "add" button which will trigger the add_new_city subroutine
        self.add_button = tk.Button(self.root , text="add", command=self.add_new_city)
        self.add_button.place(x=ADD_BUTTON_X, y=ADD_BUTTON_Y, width=75, height=35)

        # Create a "delete" button which will trigger the delete_city subroutine
        self.delete_button = tk.Button(self.root , text="delete", command=self.delete_city)
        self.delete_button.place(x=DELETE_BUTTON_X, y=DELETE_BUTTON_Y, width=75, height=35)

        # Create an "edit" button which will trigger the edit_city subroutine
        self.edit_button = tk.Button(self.root , text="edit", command=self.edit_city)
        self.edit_button.place(x=EDIT_BUTTON_X, y=EDIT_BUTTON_Y, width=75, height=35)

        # Create an "exit" button which will trigger the exit subroutine
        self.exit_button = tk.Button(self.root , text="exit", command=self.exit)
        self.exit_button.place(x=EXIT_BUTTON_X, y=EXIT_BUTTON_Y, width=75, height=35)

        # Load in the image of the map
        self.rawimage = tk.PhotoImage(file="sprites/EuropeMap.png")
        # Display the map on the right side of the screen
        self.map_display = tk.Label(self.root, image=self.rawimage)
        self.map_display.place(x=MAP_STARTX, y=0)
        # Bind all buttons to trigger the on_click_map subroutine
        # This means that whenever the map is clicked, the on_click_map subroutine will be triggered
        self.map_display.bind('<Any-Button>', self.on_click_map)

        # Create a treeview table with the columns Name , X-coordinate and Y-coordinate
        # Set to browse mode so the user can select rows
        self.table = ttk.Treeview(self.root, columns=['Name', 'X-Coordinate', 'Y-Coordinate'], selectmode='browse')
        self.table.heading('#0', text='ID')
        self.table.heading('Name', text='Name')
        self.table.heading('X-Coordinate', text='X-Coordinate')
        self.table.heading('Y-Coordinate', text='Y-Coordinate')
        self.table.column('#0', width=50)
        self.table.place(x=0, y=150, width=657, height=500)

        # Set languageID to ENGLISH so the cities will appear in English when the content management screen is loaded up
        self.languageid = ENGLISH
        # Set circle_display to None to show that the city placed circles do not exist yet
        self.circle_display = None

    # Function:     xpressed
    # Description:  Called when the red x in the top right corner is press and passes, to make the cross do nothing
    # Inputs:       None
    # Outputs:      None
    def xpressed(self):
        # Pass so that when this subroutine is called nothing happens
        # Since this subroutine is called when the X button is pressed, it will not close the window
        pass

    # Function:     language_select
    # Description:  Sets the current language for content management and refreshes the table in the new language
    # Inputs:       The index of the required selected language
    # Outputs:      None
    def language_select(self, position):
        # Loop through all languages
        for row in self.admin_link.alllanguages:
            # Check if the selected language is the same as the language in the row in alllanguages
            if position == row[1]:
                # Change the langugeID to the languageID of the selected language
                self.languageid = row[0]
        # Refresh the table so that the cities will appear in the new language
        self.display_table()

    # Function:     display_table
    # Description:  Clears the content out of the table and re-enters all the cities back into the table
    # Inputs:       None
    # Outputs:      None
    def display_table(self):
        # Clear current content of city treeview
        # Loop through the rows in the treeview
        for row in self.table.get_children():
            # Delete each row
            self.table.delete(row)
        # Add all the city information in the currently selected language
        # Loop through all the rows in allcities
        for row in self.admin_link.allcities:
            # Check if the languageID matches or is non-existant
            if row[4] == self.languageid or row[4] == "Null":
                # Insert the city into the table along with the coordinates
                self.table.insert('', 'end', text=row[0], values=[row[3], row[1], row[2]])

    # Function:     ddd_new_city
    # Description:  calls the update city name in dbinterface to write a city to the database aswell as
    #               doing validation checks on the city name, then calling for the table to be refreshed
    #               with the new city in it
    # Inputs:       None
    # Outputs:      None
    def add_new_city(self):
        # Flag to check the validation of the entries
        # Set valid to True so that when a breachment of the validation is made, it can be changed to False
        valid = True
        # Validate city name
        # Check if the city name is blank
        if len(self.city_entry.get()) < 1:
            # Set valid to False
            valid = False
            # Display a message box to tell the user that the city entered is not valid
            messagebox.showerror('validation error' , 'Please enter a valid city')
        # Loop through the characters in the city name
        for character in self.city_entry.get():
            # Check if this character is not an alphanumeric or is a digit
            if not character.isalpha() or character.isdigit():
                # Set valid to False
                valid = False
                # Display a message box to tell the user that the city entered is not valid
                messagebox.showerror('validation error', 'Please enter a valid city')
        # Check for valid city coordniates
        # Check that the city name is valid, so this is not run if it is not needed to be run
        if valid == True:
            # Check if the coordinates box was left blank
            if len(self.x_coord_entry.get()) < 1 or len(self.y_coord_entry.get()) < 1:
                # Set valid to False
                valid = False
                # Display a message box to tell the user that the coordinates entered is not valid
                messagebox.showerror('validation error', 'Please enter valid coordinates')
            else:
                # Triggered if the coordinate boxes are filled out
                # Check if the coordinates are numeric numbers
                entered_x = self.x_coord_entry.get().isnumeric()
                entered_y = self.y_coord_entry.get().isnumeric()
                if not entered_y or not entered_x:
                    # Set valid to False
                    valid = False
                    # Display a message box to tell the user that the coordinates entered is not valid
                    messagebox.showerror('validation error', 'Coordinates can only contain numbers')
                else:
                    # Triggered when the coordinates are filled out and only contain numbers
                    entered_x = int(self.x_coord_entry.get())
                    entered_y = int(self.y_coord_entry.get())
                    # Check if the coordinates are above (0,0) so that they do not go off the map
                    # Also check if the coordinates are too large for the map
                    if entered_x < 0 or entered_x > MAP_WIDTH or entered_y < 0 or entered_y > MAP_HEIGHT:
                        # Set valid to False
                        valid = False
                        # Display a message box to inform the user to input coordinates that are on the map
                        messagebox.showerror('validation error', 'Coordinates must lie on the map')
        # If validation is passed, write to database
        # Check that no validation has been breached and that editing mode is not enabled
        if valid and self.editing == False:
            # Get the data from the input boxes
            self.newCity = self.city_entry.get()
            self.newLong = self.x_coord_entry.get()
            self.newLat = self.y_coord_entry.get()
            # Add the data into the database using the admin_link
            self.admin_link.add_city(self.languageid , self.newCity, self.newLong , self.newLat)
            # Display a message informing the user that the city has been added
            messagebox.showinfo('City Created', 'City ' + self.newCity + " has been added.")
            # Refresh the table - so the new city will appear
            self.display_table()
        # Check if no validation has been breached and editing mode is enabled
        if valid and self.editing == True:
            # If this is triggered, the selected row needs to be updated with the data in the input boxes
            self.admin_link.update_city_name(self.editID , self.languageid , self.city_entry.get() , self.x_coord_entry.get() , self.y_coord_entry.get())
            # Display an infobox to tell the user that the city has been updated
            messagebox.showinfo('Change Made', 'City has been updated.')
            # Refresh the table so that the city will be updated in the table
            self.display_table()

    # Function:     edit_city
    # Description:  If not already in edit mode, collects the data from a row in the table and puts it back
    #               into the entry boxes to be edited, then when the add button is clicked, it will update the city
    #               rather than add a new city, if editing mode is already on, it will turn editing mode back off
    # Inputs:       None
    # Outputs:      None
    def edit_city(self):
        # Set the selected_item to the item that the user has selected
        self.selected_item = self.table.focus()
        # Check if editing mode was previously enabled
        if self.editing == True:
            # Set editing mode to False
            # This will mean that if editing mode is enabled, re-clicking the edit button will disable it
            self.editing = False
            # Delete the data in the input boxes
            # This makes it less easy for the user to accidentally input an identical city directly after updating it
            self.city_entry.delete(0, "end")
            self.x_coord_entry.delete(0, "end")
            self.y_coord_entry.delete(0, "end")
        # Check if an item is selected and that editing mode is enabled
        elif len(self.selected_item) > 0 and self.editing == False:
            # Set editing mode to True
            self.editing = True
            # Get the cityID of the item that needing updating
            # This will mean that when the city is re-added, it can be linked back to this city
            self.editID = self.table.item(self.selected_item).get('text')
            # Delete the current data of the city in the table
            # Replace this with the newly inputed data
            self.city_entry.delete(0, "end")
            self.city_entry.insert(0, self.table.item(self.selected_item).get('values')[0])
            self.x_coord_entry.delete(0, "end")
            self.x_coord_entry.insert(0, self.table.item(self.selected_item).get('values')[1])
            self.y_coord_entry.delete(0, "end")
            self.y_coord_entry.insert(0, self.table.item(self.selected_item).get('values')[2])

    # Function:     delete_city
    # Description:  Uses a pop-up to ask if the user is sure they want to delete, if yes is selected, the item will
    #               be deleted from the table and the database
    # Inputs:       None
    # Outputs:      None
    def delete_city(self):
        # Set the selected_item to the item that the user has selected
        self.selected_item = self.table.focus()
        # Check that an item is selected
        if len(self.selected_item) > 0:
            # Select the values in the table that need deleting
            deletedcityname = self.table.item(self.selected_item).get('values')[0]
            # Ask the user if they are sure they want to delete the entry
            delete_result = messagebox.askquestion('Delete City',
                                'Are you sure you want to delete '
                                + deletedcityname + ' in all languages?'
                                , icon='warning')
            # Check if the user responds that they are sure they want to delete the entry
            if delete_result == "yes":
                # Delete the city from the database using admin_link
                self.admin_link.delete_city(self.table.item(self.selected_item)['text'])
                # Refresh the table so the entry is no longer displayed
                self.display_table()
                # Display a message telling the user that the city was deleted
                messagebox.showinfo('Deleted', deletedcityname + ' has been deleted.')

        else:
            # Triggered when no row is selected from the treeview
            # Display a message box to tell the user to select a city if they want to delete it
            messagebox.showinfo('Select City', 'Please have a city selected in order to delete it.')

    # Function:     exit
    # Description:  destroys the content management window
    # Inputs:       None
    # Outputs:      None
    def exit(self):
        # This deletes the tkinter window - exiting back to the pygame menu
        self.root.destroy()

    # Function:     coordinate_conversion
    # Description:  Converts the coordinates from the coordinates of the tkinter window to the coordinates of the
    #               map, which would be used for the cities in the game
    # Inputs:       Old coordinates
    # Outputs:      Converted coordinates
    def coordinate_conversion(self , screen_coords):
        # Subtract the coordinates from the distance between the map and the left of the screen
        # Subtract this away from the root of the window - meaning that it will be the same no matter where the window is placed
        # This makes the X coordinate into the X coordinate which will be used in the game TODO
        new_x = (screen_coords[0] - MAP_STARTX) - (self.root.winfo_x() + 8)
        # Subtract the Y away from the root of the window
        #  This means that it will be the same no matter where the window is placed TODO
        new_y = (screen_coords[1] - self.root.winfo_y()) - 30
        # Flip the Y coordinate upside down - as tkinter and pygame start the Y coordinate at opposite ends of the screen
        new_y = 700 - new_y
        # Turn these values into coordinates
        new_coords = (new_x, new_y)
        # Return these newly converted coordinates, which can be used in the game
        return new_coords

    # Function:     on_click_map
    # Description:  called when the map is clicked on and collects the coordinates of where is clicked, it will
    #               then use the coordinate conversion function and put them into the coordinate entry boxes
    # Inputs:       None
    # Outputs:      None
    def on_click_map(self, event):
        # Select the coordinates of where the mouse pointer is located
        screen_coords = (self.root.winfo_pointerx(), self.root.winfo_pointery())
        # Use coordinate_conversion to convert these coordinates to coordinates that can be used in the game
        map_coords = self.coordinate_conversion(screen_coords)
        # Delete the current coordinates in the coordinate entry boxes
        # Replace these with the coordinates of where the map was clicked
        self.x_coord_entry.delete(0, "end")
        self.x_coord_entry.insert(0, map_coords[0])
        self.y_coord_entry.delete(0, "end")
        self.y_coord_entry.insert(0, map_coords[1])

    # Function:     show
    # Description:  Displays the content management screen and runs the mainloop
    # Inputs:       None
    # Outputs:      None
    def show(self):
        # Refresh the table
        self.display_table()
        # Run the main loop of the tkinter program
        self.root.mainloop()
