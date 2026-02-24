import os.path
from google.genai import types

schema = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory : str, directory : str="."):

    abs_path = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(abs_path, directory))

    if not os.path.exists(target_dir):
        return f"Error: The directory '{directory}' does not exist."

    valid_target_dir = os.path.commonpath([target_dir, abs_path]) == abs_path

    if not valid_target_dir:
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory."
    
    content = ""
    
    for file in os.listdir(target_dir):
        try:
            file_size = os.path.getsize(os.path.join(target_dir, file))
        except:
            content += f"Error: Could not get size for '{file}'. Skipping.\n"
            continue

        try:
            is_dir = os.path.isdir(os.path.join(target_dir, file))
        except:
            content += f"Error: Could not determine if '{file}' is a directory. Skipping.\n"
            continue
            
        content += f"- {file}: file_size={file_size} bytes, is_dir={is_dir}\n"

    return content