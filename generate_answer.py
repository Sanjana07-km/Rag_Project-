import json 
from urllib.request import Request, urlopen
prompt = """
You are a helpful AI assistant.

Answer the question using only the
provided context.

If the answer is not available in the
context, say:
I don't know based on the provided document.

Context:
Artificial Intelligence is a field of
computer science that focuses on creating
machines capable of performing tasks
that normally require human intelligence.

Question:
What is Artificial Intelligence?

Answer:
"""

# STEP 2: Prepare the request data
data = {
    "model": "phi3:mini",
    "prompt": prompt,
    "stream": False
}

# STEP 3: Convert Python dictionary into JSON
json_data = json.dumps(data).encode("utf-8")

# STEP 4: Create HTTP request
request = Request(
    "http://localhost:11434/api/generate",
    data=json_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

# STEP 5: Send request to Ollama
with urlopen(request, timeout=120) as response:

    result = json.loads(response.read().decode("utf-8"))

# STEP 6: Display LLM answer
print("\nLLM Answer:")
print(result["response"])
