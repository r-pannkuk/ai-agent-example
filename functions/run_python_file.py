import os.path
from subprocess import run
import typing
from google.genai import types

schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory with optional arguments, capturing stdout and stderr",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file",
            ),
        },
    ),
)

def run_python_file(working_directory : str, file_path : str, args : typing.Optional[typing.List[str]]=None):
    abs_path = os.path.abspath(working_directory)

    target_file = os.path.normpath(os.path.join(abs_path, file_path))

    if not os.path.exists(target_file):
        return f"Error: \"{file_path}\" does not exist"

    valid_target_file = os.path.commonpath([target_file, abs_path]) == abs_path

    if not valid_target_file:
        return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"

    if not os.path.isfile(target_file) or not target_file.endswith(".py"):
        return f"Error: \"{file_path}\" is not a Python file."
    
    command = ["python", target_file]
    command.extend(args if args else [])

    try:
        process = run(
            command,
            cwd=abs_path,
            capture_output=True,
            text=True,
            timeout=30
        )

        output = ""

        output += f"STDOUT: {process.stdout.strip()}\n"
        output += f"STDERR: {process.stderr.strip()}\n"

        if output == "":
            output = f"No output produced"

        if process.returncode != 0:
            output += '\n'
            output += f"Process exite with code {process.returncode}"

        return output

    except:
        return f"Error: executing Python file: {file_path}"
