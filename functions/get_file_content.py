import os.path
from google.genai import types
from config import MAX_CHARS

schema = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file relative to the working directory, with a maximum character limit",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory : str, file_path : str):
    abs_path = os.path.abspath(working_directory)

    target_file = os.path.normpath(os.path.join(abs_path, file_path))

    if not os.path.exists(target_file):
        return f"Error: File not found: '{file_path}'"

    valid_target_file = os.path.commonpath([target_file, abs_path]) == abs_path

    if not valid_target_file:
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"
        

    if not os.path.isfile(target_file):
        return f"Error: '{file_path}' is not a file."
    
    try:
        with open(target_file, "r", encoding="utf-8") as f:
            try:
                content = f.read(MAX_CHARS)

                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

                return content
            
            except:
                return f"Error: Could not read the content of '{file_path}'."

    except:
        return f"Error: Could not read file '{file_path}'."