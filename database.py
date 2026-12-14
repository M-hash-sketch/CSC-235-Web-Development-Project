import sqlite3
import os

# Find the database file in the same folder as this file
DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "worldcup.db"
)


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create all database tables
def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    # Teams table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Teams (
            team_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            country TEXT NOT NULL
        )
    """)

    # Brackets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Brackets (
            bracket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            bracket_name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES Users(user_id)
        )
    """)

    # Fixtures table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Fixtures (
            fixture_id INTEGER PRIMARY KEY AUTOINCREMENT,
            round_name TEXT NOT NULL,
            match_number INTEGER UNIQUE NOT NULL,
            home_team_id INTEGER,
            away_team_id INTEGER,
            FOREIGN KEY (home_team_id) REFERENCES Teams(team_id),
            FOREIGN KEY (away_team_id) REFERENCES Teams(team_id)
        )
    """)

    # Predictions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Predictions (
            prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            bracket_id INTEGER NOT NULL,
            fixture_id INTEGER NOT NULL,
            selected_winner_id INTEGER,
            FOREIGN KEY (bracket_id) REFERENCES Brackets(bracket_id),
            FOREIGN KEY (fixture_id) REFERENCES Fixtures(fixture_id),
            FOREIGN KEY (selected_winner_id) REFERENCES Teams(team_id),
            UNIQUE (bracket_id, fixture_id)
        )
    """)

    connection.commit()
    connection.close()


# Check which tables exist
def check_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """)

    tables = cursor.fetchall()

    for table in tables:
        print(table["name"])

    connection.close()
