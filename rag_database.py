
import sqlite3

DB_PATH = "rag_vectors.db"

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    embedding TEXT NOT NULL,
    source TEXT,
    page_number INTEGER,
    chunk_index INTEGER
)
""")

connection.commit()

# Verify database structure
cursor.execute("PRAGMA table_info(documents)")

columns = cursor.fetchall()

print("Database structure:")

for column in columns:
    print(column[1])

connection.close()

print("\nDatabase setup completed!")
