
import sqlite3
import json

connection = sqlite3.connect("rag_vectors.db")
cursor = connection.cursor()

# STEP 1: Count total chunks

cursor.execute("SELECT COUNT(*) FROM documents")
total = cursor.fetchone()[0]

print("Total stored chunks:", total)


# STEP 2: Count unique source documents

cursor.execute(
    "SELECT COUNT(DISTINCT source) FROM documents"
)

print("Total PDF documents:", cursor.fetchone()[0])


# STEP 3: Display chunks by source

cursor.execute("""
    SELECT source, COUNT(*)
    FROM documents
    GROUP BY source
""")

print("\nChunks per document:")

for row in cursor.fetchall():
    print(row)


# STEP 4: Inspect first stored chunk

cursor.execute("""
    SELECT id, content, embedding, source,
           page_number, chunk_index
    FROM documents
    LIMIT 1
""")

row = cursor.fetchone()

if row:

    chunk_id, content, embedding_json, source, page, index = row

    embedding = json.loads(embedding_json)

    print("\nFirst chunk details:")
    print("ID:", chunk_id)
    print("Source:", source)
    print("Page:", page)
    print("Chunk index:", index)
    print("Content:", content[:200])
    print("Embedding dimensions:", len(embedding))


else:
    print("No records found!")


connection.close()
