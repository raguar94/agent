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
        dir_name = f"'{directory}'"
        output_string: str = f"Result for {dir_name if directory != "." else "current"} directory:\n"

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            output_string += f' Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
            return f'{output_string}'

        if not os.path.isdir(target_dir):
            output_string += f' Error: "{directory}" is not a directory\n'
            return f'{output_string}'

        for element in os.listdir(target_dir):
            file_path = os.path.normpath(os.path.join(target_dir, element))
            file_str: str = ' - ' + element
            file_str += f': file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)} \n'
            output_string += file_str

        return f'{output_string}'

    except Exception as e:
        print(f"Error: {e}")
