import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute the code in a python file in a specified directory relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a .py file to be executed, relative to the working directory.",
                },
                "args": {
                    "type": "list[string]",
                    "description": "Additional optional arguments to be added to the command to be run (defaults to None)."
                },
            },
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir: str = os.path.abspath(working_directory)
        full_path: str = os.path.normpath(os.path.join(working_dir, file_path))
        valid_target_dir: bool = os.path.commonpath([working_dir, full_path]) == working_dir

        # Error checks
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # Adds any provided arguments to the command to be run
        command = ["python3", full_path]
        if args != None:
            command.extend(args)

        completed_process: subprocess.CompletedProcess[str] = subprocess.run(command, cwd=working_dir, capture_output=True, timeout=30, text=True, check=False)
        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"
        if completed_process.stdout == None and completed_process.stderr == None:
            return "No output produced"
        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}\n------------------------------\n"

    except Exception as e:
        return f"Error: executing Python file: {e}"
