
import sqlite3

connection = sqlite3.connect("rag_vectors.db")
cursor = connection.cursor()

# Get existing column names
cursor.execute("PRAGMA table_info(documents)")
existing_columns = [column[1] for column in cursor.fetchall()]

# Add missing columns safely
new_columns = {
    "source": "TEXT",
    "page_number": "INTEGER",
    "chunk_index": "INTEGER"
}

for column_name, data_type in new_columns.items():

    if column_name not in existing_columns:

        cursor.execute(
            f"ALTER TABLE documents ADD COLUMN {column_name} {data_type}"
        )

        print(f"Added column: {column_name}")

    else:
        print(f"Column already exists: {column_name}")

connection.commit()

# Verify updated structure
cursor.execute("PRAGMA table_info(documents)")

print("\nUpdated database structure:")

for column in cursor.fetchall():
    print(column[1])

connection.close()

print("\nDatabase migration completed!")
