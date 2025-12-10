import sqlite3
from itertools import groupby

class Database:
    def __init__(self, db_path):
        self.db_path = db_path

    def get_connection(self):
        # Establishes a connection to the SQLite database
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Sets the row_factory to retrieve rows as dictionaries
        return conn

    def get_numberPlates(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Executes a SELECT query to retrieve all rows from the "numberplates" table
            cursor.execute("SELECT * FROM numberplates")
            return cursor.fetchall()  # Returns all fetched rows as a list of dictionaries

    def add_numberPlates(self, plate):
        with self.get_connection() as conn:
            # Executes an INSERT query to add a new number plate to the "numberplates" table
            conn.execute("INSERT INTO numberplates (plate) VALUES (?)", (plate,))

    # -- Update + Delete --
    def update_numberPlate(self, plate_id, new_plate):
        with self.get_connection() as conn:
            # Executes an UPDATE query to modify an existing number plate
            # Reference: DigitalOcean – Using SQLite in Flask (update example)
            # https://www.digitalocean.com/community/tutorials/how-to-use-an-sqlite-database-in-a-flask-application
            conn.execute("UPDATE numberplates SET plate = ? WHERE id = ?", (new_plate, plate_id))

    def delete_numberPlate(self, plate_id):
        with self.get_connection() as conn:
            # Executes a DELETE query to remove a number plate
            # Reference: AskPython – Flask CRUD Application (delete example)
            # https://www.askpython.com/python-modules/flask/flask-crud-application
            conn.execute("DELETE FROM numberplates WHERE id = ?", (plate_id,))