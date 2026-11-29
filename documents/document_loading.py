
from langchain_community.document_loaders import PyPDFLoader

# STEP 1: Load PDF
loader = PyPDFLoader("documents/sample.pdf")

# STEP 2: Extract documents
documents = loader.load()

# STEP 3: Display extracted content
print("Total pages:", len(documents))

for i, doc in enumerate(documents):
    print("\nPage:", i + 1)

    print("Content:")
    print(doc.page_content[:500])

    print("Metadata:")
    print(doc.metadata)
