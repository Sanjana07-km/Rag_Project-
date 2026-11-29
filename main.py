
import re
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


# STEP 1: PDF ingestion
reader = PdfReader("documents/sample.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text() or ""

print("PDF extraction completed!")

# STEP 2: Text cleaning
cleaned_text = re.sub(r'\s+', ' ', text)
cleaned_text = cleaned_text.strip()

print("\nCLEANED TEXT:")
print(cleaned_text)

# STEP 3: Text chunking
words = cleaned_text.split()

chunk_size = 100
overlap = 20
step = chunk_size - overlap

chunks = []

for i in range(0, len(words), step):
    chunk = words[i:i + chunk_size]

    if not chunk:
        break

    chunks.append(" ".join(chunk))

print("\nTOTAL CHUNKS:", len(chunks))
#load embedding model 
model = SentenceTransformer("all-MiniLM-L6-v2")

#generate embeddings
embeddings = model.encode(chunks)
print("\nEMBEDDING GENERATION COMPLETED")

#Generate embeddings
print("Number of embeddings:",len(embeddings))
print("Embedding dimensions:",embeddings.shape)

# STEP 4: Display chunks
if len(chunks) > 0:
    print("\nFIRST CHUNK:")
    print(chunks[0])

    print("\nFIRST EMBEDDING:")
    print(embeddings[0])

