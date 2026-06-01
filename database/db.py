import sqlite3

DB_PATH = 'marcaciones.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

# Alias compatible con los servicios existentes
get_connection = get_db_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    with open('database/schema.sql', 'r', encoding='utf-8') as f:
        cursor.executescript(f.read())
        
    conn.commit()
    conn.close()