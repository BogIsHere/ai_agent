import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path: str = os.path.abspath(working_directory)
        full_path: str = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir: bool = os.path.commonpath([abs_path, full_path]) == abs_path

        if directory == ".":
            print("Result for current directory:")
        else:
            print(f"Result for \"{directory}\" directory:")

        if not valid_target_dir:
            return f'   Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
        if "." in full_path:
            return f'   Error: "{full_path}" is not a directory\n'


        contents: list[str] = os.listdir(full_path)
        result = ""

        for content in contents:
            file_path = f"{full_path}/{content}"
            file_size: int = os.path.getsize(file_path)
            is_dir: bool = os.path.isdir(file_path)
            result += "    - " + f"{content}: file_size={file_size} bytes, is_dir={is_dir}\n"

        return result
    except Exception as e:
        return f"   Error: {e}\n"
