import os
import subprocess
from google.genai import types


def run_python_file(working_dir: str, file_path: str, args = []):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.abspath(os.path.join(working_dir, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f"Error {file_path} is not in the working dir"
    
    if not os.path.isfile(abs_file_path):
        return f"Error {file_path} is not a file"
    
    if not file_path.endswith(".py"):
        return f"Error: {file_path} not a python file"
    
    try:
        final_args = ["python", file_path]
        final_args.extend(args)
        output = subprocess.run(final_args, cwd = abs_working_dir, timeout = 30, capture_output = True)
        return {
            "returncode": output.returncode,
            "stdout": output.stdout.decode('utf-8', errors='ignore'),
            "stderr": output.stderr.decode('utf-8', errors='ignore'),
            "args": output.args
        }
    
    except Exception as e:
        return f" Error: Executing file {file_path}"
    

# schema_run_python_file = types.FunctionDeclaration(
#     name="run_python_file",
#     description="Runs a python file with python3 interpreter. Accepts additional CLI args as optional array",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="file path to run, relative to the working directory (default is the working directory itself)",
#             ),
#             "args": types.Schema(
#                 type=types.Type.ARRAY,
#                 description="an optinal array of strings to be used as the cli args for the python file",
#                 items=types.Schema(
#                     type=types.Type.STRING
#                 )
#             )
#         },
#     ),
# )


schema_run_python_file = {
  "name": "run_python_file",
  "description": "Runs a python file with python3 interpreter. Accepts additional CLI args as optional array",
  "parameters": {
    "type": "object",
    "properties": {
      "file_path": {
        "type": "string",
        "description": "file path to run, relative to the working directory (default is the working directory itself)"
      },
      "args": {
        "type": "array",
        "description": "an optinal array of strings to be used as the cli args for the python file",
        "items": {
          "type": "string"
        }
      }
    }
  }
}