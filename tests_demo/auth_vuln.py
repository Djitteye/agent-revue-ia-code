import sqlite3

API_SECRET = "sk-live-9876543210secretkey"

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Faille : Injection SQL par concaténation de chaîne
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()
