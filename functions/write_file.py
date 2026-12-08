import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write the specified content to a file in the specified file path relative to the working directory. Overwrites file if it already exist. Otherwise, creates new file and write the specified content to it.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to file to be written to, relative to the working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "Content to be written to the specified file."
                },
            },
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir: str = os.path.abspath(working_directory)
        full_path: str = os.path.normpath(os.path.join(working_dir, file_path))
        valid_target_dir: bool = os.path.commonpath([working_dir, full_path]) == working_dir

        # Error checks
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(working_dir, exist_ok=True)

        with open(full_path, mode="w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
