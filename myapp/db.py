import sqlite3
import os
import re

DB_PATH = "add.db"

def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
        '''
        CREATE TABLE inputs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_text TEXT,
            output_text TEXT,
            token_count INTEGER,
            created_at TEXT
        )
        '''
        )
        conn.commit()
        conn.close()

def db_query(query, params=(), fetch=False):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(query, params)
    result = c.fetchall() if fetch else None
    conn.commit()
    conn.close()
    return result

# Simplified tokenizer
TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_]+|[^A-Za-z0-9_ ]")

def count_tokens(text):
    if not text:
        return 0
    return len(TOKEN_PATTERN.findall(text))

