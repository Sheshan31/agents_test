import os
from google.genai import types


def write_file(working_dir, file_path, content):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.abspath(os.path.join(working_dir, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f"Error {file_path} is not in the working dir"
    
    parent_dir = os.path.dirname(abs_file_path)

    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except Exception as e:
            return f"Error: could not create parent dir {parent_dir}, {str(e)}"
    
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)

        return f"Success writing to file {file_path}, {len(content)} chars"
    except Exception as e:
        return f"Error writing to file {file_path}"




# schema_write_files_content = types.FunctionDeclaration(
#     name="write_file",
#     description="Overwrites an existing file or writes new file if it doesnt exists in parent dirs safely, constraint to current working dir",
#     parameters=types.Schema(
#         type=types.Type.OBJECT,
#         properties={
#             "file_path": types.Schema(
#                 type=types.Type.STRING,
#                 description="file path to write",
#             ),
#             "content": types.Schema(
#                 type=types.Type.STRING,
#                 description="content that needs to be written to file as a string",
#             ),
#         },
#     ),
# )

schema_write_files_content = {
  "name": "write_file",
  "description": "Overwrites an existing file or writes new file if it doesnt exists in parent dirs safely, constraint to current working dir",
  "parameters": {
    "type": "object",
    "properties": {
      "file_path": {
        "type": "string",
        "description": "file path to write"
      },
      "content": {
        "type": "string",
        "description": "content that needs to be written to file as a string"
      }
    }
  }
}