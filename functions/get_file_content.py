import os

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns a string of the contents of the file in a specified directory relative to the working directory, truncates the string at 10,000 characters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read from returning it's content as a string, relative to the working directory.",
                },
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    # Get Abs path and abs file path and check if its a valid path
    try:
        working_dir: str = os.path.abspath(working_directory)
        full_path: str = os.path.normpath(os.path.join(working_dir, file_path))
        valid_target_dir: bool = os.path.commonpath([working_dir, full_path]) == working_dir

        # Error checks
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

    # Open the file and retrieve it's text up to MAX_CHARS and return it
        with open(full_path) as file:
           content = file.read(MAX_CHARS)
           if file.read(1):
               content += f"[...File]\"{file_path}\" truncated at {MAX_CHARS} characters]\n"
           return content + "\n"
    except Exception as e:
        return f"Error: {e}"
