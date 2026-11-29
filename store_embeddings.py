
import os
import re
import sqlite3
import json

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# STEP 1: Load embedding model

model = SentenceTransformer("all-MiniLM-L6-v2")


# STEP 2: Read all PDF files

DOCUMENT_FOLDER = "documents"

all_chunks = []

for filename in os.listdir(DOCUMENT_FOLDER):

    if not filename.lower().endswith(".pdf"):
        continue

    file_path = os.path.join(DOCUMENT_FOLDER, filename)

    reader = PdfReader(file_path)

    print(f"\nProcessing: {filename}")

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        cleaned_text = re.sub(r"\s+", " ", text).strip()

        if not cleaned_text:
            continue

        # STEP 3: Chunk text

        words = cleaned_text.split()

        chunk_size = 100
        overlap = 20
        step = chunk_size - overlap

        for i in range(0, len(words), step):

            chunk_words = words[i:i + chunk_size]

            if not chunk_words:
                break

            chunk_text = " ".join(chunk_words)

            all_chunks.append({
                "content": chunk_text,
                "source": filename,
                "page_number": page_number,
                "chunk_index": len(all_chunks)
            })


print("\nTotal chunks:", len(all_chunks))


if not all_chunks:
    raise ValueError("No text chunks found. Check your PDF files.")


# STEP 4: Generate embeddings

texts = [chunk["content"] for chunk in all_chunks]

embeddings = model.encode(texts, show_progress_bar=True)

print("Embeddings generated:", len(embeddings))


# STEP 5: Connect to database

connection = sqlite3.connect("rag_vectors.db")
cursor = connection.cursor()

# Remove previously stored chunks for these PDFs

sources = set(chunk["source"] for chunk in all_chunks)

for source in sources:
    cursor.execute(
        "DELETE FROM documents WHERE source = ?",
        (source,)
    )


# STEP 6: Store chunks and metadata

for chunk, embedding in zip(all_chunks, embeddings):

    embedding_json = json.dumps(embedding.tolist())

    cursor.execute("""
        INSERT INTO documents
        (content, embedding, source, page_number, chunk_index)
        VALUES (?, ?, ?, ?, ?)
    """, (
        chunk["content"],
        embedding_json,
        chunk["source"],
        chunk["page_number"],
        chunk["chunk_index"]
    ))


connection.commit()
connection.close()


print("\nAll documents and embeddings stored successfully!")
