import sqlite3                     # allows python to communicate with SQLite
from pathlib import Path           # allows us to work with file paths across different operating systems


project_root = Path(__file__).resolve().parent.parent # main project diretory

database_path = project_root / "database" / "tuition_centre.db"    # stores the database in the database folder


def get_connection():            # function for creating a connection to the database
    
    connection = sqlite3.connect(database_path)    # creates a connection to the database
    connection.execute("PRAGMA foreign_keys = ON")       # foreign key support enabled
    return connection
