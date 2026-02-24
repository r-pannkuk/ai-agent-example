import os.path
from google.genai import types

schema = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory, creating directories if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory : str, file_path : str, content : str):
    abs_path = os.path.abspath(working_directory)

    target_file = os.path.normpath(os.path.join(abs_path, file_path))

    valid_target_file = os.path.commonpath([target_file, abs_path]) == abs_path

    if not valid_target_file:
        return f"Error: Cannot open '{file_path}' as it is outside the permitted working directory"

    if os.path.isdir(target_file):
        return f"Error: '{file_path}' is not a file."
    
    try:
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
    except:
        return f"Error: Could not create directories for '{file_path}'."
    
    try:
        with open(target_file, "w", encoding="utf-8") as f:
            f.write(content)
            return f"Successfully wrote to '{file_path}' ({len(content)} characters written)"
    except:
        return f"Error: Could not write to '{file_path}'."