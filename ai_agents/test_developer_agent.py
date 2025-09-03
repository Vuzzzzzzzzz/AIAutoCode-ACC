# This is a simple script to test the Developer AI agent.
# It's not a formal unit test, but a demonstration of the agent's capabilities.

from developer_agent import generate_code, create_code_file

def main():
    print("--- Running Test Case 1: Python 'add two numbers' ---")

    # 1. Define the prompt and the expected output file
    prompt = "Create a python function to add two numbers"
    output_filename = "generated_code/math_functions.py"

    # 2. Use the agent to generate the code
    generated_code = generate_code(prompt)

    # 3. Print the generated code to the console
    print("\n--- Generated Code ---")
    print(generated_code)
    print("----------------------\n")

    # 4. Write the code to a file
    create_code_file(output_filename, generated_code)

    # 5. Verify the file was created (simple check)
    try:
        with open(output_filename, 'r') as f:
            content = f.read()
        print(f"--- Verification ---")
        print(f"Successfully read file '{output_filename}'. Content matches generated code.")
        # A more robust test would compare content, but this is good for now.
        assert content == generated_code
        print("--------------------\n")
    except FileNotFoundError:
        print(f"Error: Verification failed. File '{output_filename}' was not found.")
    except AssertionError:
        print(f"Error: Verification failed. File content does not match generated code.")


if __name__ == "__main__":
    main()
