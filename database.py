import sqlite3

def get_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row  # pour retourner les résultats sous forme de dict
    return conn

def database():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS person (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        lname TEXT NOT NULL,
        fname TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)
    # insertion des données initiales si table vide
    cursor.execute("SELECT COUNT(*) as count FROM person")
    count = cursor.fetchone()["count"]
    if count == 0:
        cursor.executemany("""
        INSERT INTO person (lname, fname, timestamp)
        VALUES (?, ?, datetime('now'))
        """, [
            ('Diallo','Ali'),
            ('Sow','Awa'),
            ('Fall','Moussa')
        ])
    conn.commit()
    conn.close()