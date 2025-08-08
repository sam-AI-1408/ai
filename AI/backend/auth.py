# backend/auth.py
import sqlite3

def register_user(username, password):
    try:
        conn = sqlite3.connect('sam_ai.db')
        c = conn.cursor()
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        c.execute("INSERT INTO levels (username, xp, level) VALUES (?, 0, 1)", (username,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def login_user(username, password):
    conn = sqlite3.connect('sam_ai.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()
    return user is not None
