import sqlite3
from datetime import datetime

DB_NAME = 'sam_ai.db'

def log_study_session(username, subject, hours):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO academics (username, subject, hours, date) VALUES (?, ?, ?, ?)",
              (username, subject, hours, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()

def get_study_sessions(username):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT subject, hours, date FROM academics WHERE username = ?", (username,))
    sessions = c.fetchall()
    conn.close()
    return sessions
