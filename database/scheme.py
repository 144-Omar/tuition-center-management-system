from database.connection import get_connection # import database connection function from connection.py

def create_tables():        # function for creating database tables

    connection = get_connection()        # creates connection to the SQLite database
    cursor = connection.cursor()         # creates a cursor to execute SQL commands

    # Users table
    cursor.execute("""                                              
        CREATE TABLE IF NOT EXISTS Users (
            UserID INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            PasswordHash TEXT NOT NULL,
            Role TEXT NOT NULL
                CHECK (Role IN ("Manager", "Tutor"))
        )
    """)


    # Parents table
    cursor.execute("""                                               
        CREATE TABLE IF NOT EXISTS Parents (
            ParentID INTEGER PRIMARY KEY AUTOINCREMENT,
            FirstName TEXT NOT NULL,
            LastName TEXT NOT NULL,
            Email TEXT NOT NULL,
            Phone TEXT NOT NULL
        )
    """)

    # Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
            FirstName TEXT NOT NULL,
            LastName TEXT NOT NULL,
            ParentID INTEGER NOT NULL,
            Email TEXT,
            Phone TEXT,
            TargetGrade TEXT,

            FOREIGN KEY (ParentID)
                REFERENCES Parents(ParentID)
        )
    """)

    # Tutors table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Tutors (
            TutorID INTEGER PRIMARY KEY AUTOINCREMENT,
            UserID INTEGER NOT NULL UNIQUE,
            FirstName TEXT NOT NULL,
            LastName TEXT NOT NULL,
            Email TEXT NOT NULL,
            Phone TEXT NOT NULL,
            Subjects TEXT NOT NULL,

            FOREIGN KEY (UserID)
                REFERENCES Users(UserID)
        )
    """)

    connection.commit()
    connection.close()