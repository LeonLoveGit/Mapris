# Module:           Database
# Description:      Manages the connection and queries to the database

import sqlite3

# Class:            dbinterface
# Description:      Manages the connection between the program and the database
class dbinterface:
    # Class variables
    # List of on-screen text in the current language
    current_text = []

    # Function:     Constructor method
    # Description:  Initialises the connection with the database, loads a list of supported languages and loads
    #               the cities and texts
    # Inputs:       None
    # Outputs:      None
    def __init__(self):
        # Create connection to the database
        with sqlite3.connect("DBMapris.db") as self.db:
            # Create a cursor for the database
            self.cursor = self.db.cursor()
        # Load list of supported languages
        self.cursor.execute("SELECT * from TBLanguages")
        self.alllanguages = self.cursor.fetchall()
        # Load in cities
        self.load_cities()

    # Function:     load_cities
    # Description:  creates a list of all the cities on the database, the language they are in, and their coordinates
    # Inputs:       None
    # Outputs:      None
    def load_cities(self):
        # Find the city names along with their coordinates
        template = """SELECT TBCities.CityID , TBCities.XCoordinate , TBCities.YCoordinate , TBNames.CityName, TBNames.LanguageID
                    FROM TBCities
                    LEFT OUTER JOIN TBNames on TBCities.CityID=TBNames.CityID"""
        # Query the database to select the names, IDs , coordinates and language of each city name from TBCities and TBNames
        self.cursor.execute(template.format())
        # Create a list of all cities in all languages
        self.allcities = self.cursor.fetchall()

    # Function:     load_text
    # Description:  creates a list of all the text on the database and the language they are in
    # Inputs:       None
    # Outputs:      None
    def load_text(self):
        # Find the text along with the language that it is in
        template = """SELECT TBText.TextID , TBText.LanguageID , TBText.TextInLanguage
                            FROM TBText """
        # Query the database to select the text , language the text is in and ID of the text from TBText
        self.cursor.execute(template.format())
        # Create a list with all text in all languages
        self.alltext = self.cursor.fetchall()

    # Function:     load_high_scores
    # Description:  Creates a list of all the scores on the database with the name of the player that got them
    # Inputs:       None
    # Outputs:      None
    def load_high_scores(self):
        # Find the scores and the player which got them
        template = """SELECT TBHighScore.Player , TBHighScore.Score 
                                    FROM TBHighScore """
        # Query the database to select the player name and their score from TBHighScore
        self.cursor.execute(template.format())
        # Create a list of all scores and the name of the player who got them
        self.allscores = self.cursor.fetchall()

    # Function:     add_score
    # Description:  Inserts a new score into the database, with the name of the player that got it
    # Inputs:       Score and name of the player
    # Outputs:      None
    def add_score(self , user , score):
        # Add the scores and the player that got them into the highscore table
        template = """INSERT INTO TBHighScore (Player , Score , MapID)
                            VALUES ('{x}' , {y} , 1)"""
        # Insert the score and the name of the player who got it into TBHighScore
        self.cursor.execute(template.format(x=user , y=score))
        self.db.commit()

    # Function:     Add city
    # Description:  Inserts a new city into the database, along with its coordinates
    # Inputs:       The name of the city, its location and the language that the city name is in
    # Outputs:      None
    def add_city(self, language , cityname , xcoordinate , ycoordinate):
        # Add the new city to the city table
        template = """INSERT INTO TBCities (XCoordinate, YCoordinate, MapID)
                    VALUES ({x} , {y} , 1)"""
        # Insert the new coordinates into TBCities
        self.cursor.execute(template.format(x=xcoordinate , y=ycoordinate))
        self.db.commit()
        # Create a new ID so that both queries are added to the same city
        newcityid = self.cursor.lastrowid

        # Add names for city in every language into the names table
        template = """INSERT INTO TBNames (CityID , LanguageID , CityName)
                    VALUES ({city} , {language} , '{newname}')"""

        # Loop through the rows in alllanguages
        for row in self.alllanguages:
            # The language of the city in this row
            current_lang = row[0]
            # Check if the city is in the language that it is being added to TODO
            if row[0] == language:
                # Insert new city into TBNames with ID, the language the user is in and the name of the city
                tempsql = template.format(city=newcityid , language=current_lang , newname=cityname)
                self.cursor.execute(tempsql)
            # Check if the language in the row is not the language of the city name
            else:
                # Add a blank name so that a new name can later be added in a different language
                self.cursor.execute(template.format(city=newcityid, language=current_lang , newname=""))
            self.db.commit()
        # Reload the city list so that the new city will appear in the table
        self.load_cities()

    # Function:     update_city_name
    # Description:  Updates the name of a city and the coordinates of the city in both the cities and names tables
    # Inputs:       IDs of the city and language, the new name, and the position of the city
    # Outputs:      None
    def update_city_name(self, cityID , languageID , updated_name , xcoord , ycoord):
        # Update the name of the city with the new name
        template = """UPDATE TBNames
                    SET CityName = ('{newname}')
                    WHERE CityID = {cityID} and LanguageID = {language}"""
        # Update TBNames to have the new name insted of the name that was there previously
        self.cursor.execute(template.format(cityID=cityID, language=languageID, newname=updated_name))
        self.db.commit()
        # Update the coordinates to new coordinates
        template = """UPDATE TBCities
                    SET XCoordinate = ({x}) , YCoordinate = ({y})
                    WHERE CityID = {cityID}"""
        # Update X and Y coordinates in TBCities to replace old coordinates
        self.cursor.execute(template.format(cityID=cityID, x=xcoord , y=ycoord))
        self.db.commit()
        # Reload the city list so these changes will appear in the table
        self.load_cities()

    # Function:     delete_city
    # Description:  Deletes the city from the database, from both the names and cities tables
    # Inputs:       The ID of the city
    # Outputs:      None
    def delete_city(self, cityID):
        # Delete all the names of the given city
        template = """DELETE FROM TBNames
                    WHERE TBNames.CityID={city}"""
        # Delete all the city from TBNames
        self.cursor.execute(template.format(city=cityID))
        self.db.commit()

        # Delete all other versions of the city in different languages
        template = """DELETE FROM TBCities
                    WHERE TBCities.CityID={city}"""
        # Delete all cities in TBCities with the same cityID
        self.cursor.execute(template.format(city=cityID))
        self.db.commit()
        self.load_cities()



