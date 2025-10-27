import sqlite3

def init_db():
    conn = sqlite3.connect("cti.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS lookups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    value TEXT,
                    score INTEGER,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )""")
    conn.commit()
    conn.close()

def save_result(value, score):
    conn = sqlite3.connect("cti.db")
    c = conn.cursor()
    c.execute("INSERT INTO lookups (value, score) VALUES (?, ?)", (value, score))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect("cti.db")
    c = conn.cursor()
    c.execute("SELECT value, score, timestamp FROM lookups ORDER BY id DESC LIMIT 10")
    data = c.fetchall()
    conn.close()
    return data

# Initialize DB at import
init_db()
