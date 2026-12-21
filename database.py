import sqlite3
from datetime import datetime

DATABASE_NAME = "archai.db"


# Create database and table
def create_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS designs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            design_name TEXT,
            length REAL,
            width REAL,
            bedrooms INTEGER,
            bathrooms INTEGER,
            kitchen INTEGER,
            living_room INTEGER,
            parking TEXT,
            layout_style TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


# Save floor plan
def save_design(
    design_name,
    length,
    width,
    bedrooms,
    bathrooms,
    kitchen,
    living_room,
    parking,
    layout_style
):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO designs (
            design_name,
            length,
            width,
            bedrooms,
            bathrooms,
            kitchen,
            living_room,
            parking,
            layout_style,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        design_name,
        length,
        width,
        bedrooms,
        bathrooms,
        kitchen,
        living_room,
        parking,
        layout_style,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


# Get all saved designs
def get_designs():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM designs ORDER BY id DESC")

    designs = cursor.fetchall()

    connection.close()

    return designs


# Delete a saved design
def delete_design(design_id):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM designs WHERE id = ?",
        (design_id,)
    )

    connection.commit()
    connection.close()