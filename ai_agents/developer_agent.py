import os

def generate_code(prompt: str) -> str:
    """
    Generates a block of code based on a simple prompt.
    This is a basic simulation of a real AI model.
    """
    print(f"Developer Agent: Received prompt - '{prompt}'")

    # Convert prompt to lowercase for simple matching
    normalized_prompt = prompt.lower()

    if "python" in normalized_prompt and "add two numbers" in normalized_prompt:
        print("Developer Agent: Recognized request for a Python addition function.")
        code = """\
def add(a, b):
    \"\"\"This function adds two numbers.\"\"\"
    return a + b
"""
        return code
    elif "javascript" in normalized_prompt and "hello world" in normalized_prompt:
        print("Developer Agent: Recognized request for a JavaScript Hello World.")
        code = """\
console.log("Hello, World!");
"""
        return code
    else:
        print("Developer Agent: Did not recognize the prompt. Returning a default placeholder.")
        return "# TODO: Code generation for this prompt is not implemented yet."

def create_code_file(filepath: str, code: str):
    """
    Writes the generated code to a specified file.
    Creates directories if they don't exist.
    """
    try:
        # Ensure the directory exists
        dir_name = os.path.dirname(filepath)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)

        with open(filepath, 'w') as f:
            f.write(code)
        print(f"Developer Agent: Successfully wrote code to {filepath}")
    except IOError as e:
        print(f"Error: Could not write to file {filepath}. Reason: {e}")
