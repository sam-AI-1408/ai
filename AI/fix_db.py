import sqlite3

# This should be the same path to your main database file
conn = sqlite3.connect("sam_ai.db")  # Change this to your real DB name if needed
c = conn.cursor()

# This will add the 'status' column if it doesn't exist
try:
    c.execute("ALTER TABLE tasks ADD COLUMN status TEXT DEFAULT 'incomplete'")
    print("✅ 'status' column added successfully.")
except sqlite3.OperationalError as e:
    print("⚠️ Maybe the column already exists or there is another issue:", e)

conn.commit()
conn.close()
