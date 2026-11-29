
import ast
import os

PROJECT_DIR = "."

IGNORE_DIRS = {"rag_env", "__pycache__", ".git"}

print("=" * 60)
print("             RAG PROJECT AUTOMATED AUDIT")
print("=" * 60)

for root, dirs, files in os.walk(PROJECT_DIR):

    dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

    for file in sorted(files):

        if not file.endswith(".py"):
            continue

        path = os.path.join(root, file)

        print(f"\n\nFILE: {path}")
        print("-" * 50)

        with open(path, "r", encoding="utf-8") as f:
            source = f.read()

        try:
            tree = ast.parse(source)
        except SyntaxError as e:
            print("Syntax error:", e)
            continue

        for node in ast.walk(tree):

            if isinstance(node, (ast.Import, ast.ImportFrom)):
                print("IMPORT:", ast.unparse(node))

            elif isinstance(node, ast.FunctionDef):
                print("FUNCTION:", node.name)

            elif isinstance(node, ast.ClassDef):
                print("CLASS:", node.name)

print("\n\nAUDIT COMPLETED!")
