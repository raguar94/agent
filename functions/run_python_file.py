import os
import subprocess
import sys

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs or Executes Python files with optional arguments in a specified file path relative to the working directory, providing the execution output of the program",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path path to run the program, relative to the working directory.",
                },
                "args" : {
                    "type" : "array",
                    "items" : {
                        "type" : "string",
                        "description": "Argument passed to the python program",
                    },
                    "description": "Arguments passed over to the python program that we want to run"
                }
            },
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory \n'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file \n'

        if target_dir[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file \n'

        command = ["python", target_dir]

        if args is not None:
            for arg in args:
                command.extend(arg)

        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30, check=True)
        output_str : str = ''
        if completed_process.returncode != 0:
             output_str += f"Process exited with code {completed_process.returncode}\n"

        if completed_process.stderr == None and completed_process.stdout == None:
            output_str += "No output produced.\n"

        if completed_process.stdout != None:
            output_str += f"STDOUT: {completed_process.stdout}\n"

        if completed_process.stderr != None:
            output_str += f"STDERR: {completed_process.stderr}\n"

        return output_str

    except Exception as e:
        print(f"Error: executing Python file: {e}")
