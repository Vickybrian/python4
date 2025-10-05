def read_file(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None
    except:
        print(f"Error: Could not read file '{filename}'.")
        return None

def write_file(filename, content):
    try:
        with open(filename, 'w') as file:
            file.write(content)
        return True
    except:
        print(f"Error: Could not write to file '{filename}'.")
        return False

def modify_content(content):
    # Simple modification: convert to uppercase
    return content.upper()

# Main program
filename = input("Enter filename to read: ")

content = read_file(filename)
if content is None:
    exit()

modified_content = modify_content(content)

new_filename = "modified_" + filename
if write_file(new_filename, modified_content):
    print(f"Success! Modified file saved as: {new_filename}")