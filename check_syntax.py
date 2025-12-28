import os
import py_compile
import sys

def check_syntax(start_dir):
    error_files = []
    for root, dirs, files in os.walk(start_dir):
        # Skip common non-project directories
        if ".git" in dirs:
            dirs.remove(".git")
        if "__pycache__" in dirs:
            dirs.remove("__pycache__")
        if ".venv" in dirs:
            dirs.remove(".venv")
        if "venv" in dirs:
            dirs.remove("venv")
            
        for file in files:
            if file.endswith(".py") and file != "check_syntax.py":
                full_path = os.path.join(root, file)
                try:
                    py_compile.compile(full_path, doraise=True)
                except py_compile.PyCompileError as e:
                    error_files.append((full_path, str(e)))
                except Exception as e:
                    error_files.append((full_path, f"Unexpected error: {str(e)}"))

    if error_files:
        print("Found errors in the following files:")
        for path, error in error_files:
            print(f"File: {path}")
            print(f"Error: {error}")
            print("-" * 40)
    else:
        print("No syntax errors found in Python files.")

if __name__ == "__main__":
    check_syntax(".")
