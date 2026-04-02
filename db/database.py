import sqlite3
import os

DB_PATH=os.path.join("data","database.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        NAME TEXT,
        PATH TEXT,
        THUMBNAIL_PATH TEXT,
        TAGS TEXT,
        DESCRIPTION TEXT,
        UPLOAD_DATE DATE,
        LECTURE_DATE DATE,
        TOTAL_PAGES INTEGER
        )
        """)
    print("database initialized successfully")
    conn.commit()
    conn.close()