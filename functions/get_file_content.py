import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.abspath(os.path.join(working_dir, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f"Error {file_path} is not in the working dir"
    
    if not os.path.isfile(abs_file_path):
        return f"Error {file_path} is not a file"
    
    file_content = ""
    try:
        with open(abs_file_path, "r") as f:
            file_content = f.read(MAX_CHARS)

            if len(file_content) >= MAX_CHARS:
                file_content += f"..File {file_path} truncated to {MAX_CHARS}"
        
        return file_content
    except Exception as e:
        return f"Exception reading file: {str(e)}"


# schema_get_file_content = types.FunctionDeclaration(
#     name="get_file_content",
#     description="Read files content from the given file path as a string, constrained to working directory",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="file path the working directory (default is the working directory itself)",
#             ),
#         },
#     ),
# )

schema_get_file_content = {
  "name": "get_file_content",
  "description": "Read files content from the given file path as a string, constrained to working directory",
  "parameters": {
    "type": "object",
    "properties": {
      "file_path": {
        "type": "string",
        "description": "file path the working directory (default is the working directory itself)"
      }
    }
  }
}