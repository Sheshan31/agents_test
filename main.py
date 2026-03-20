from google import genai
from google.genai import types
from dotenv import load_dotenv
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_files_content
import json
from call_function import call_function

import os, sys

# Load environment variables from .env file
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

def main():
    print("Hello from sample-agent!")
    system_prompt = f"""
        You are a helpful AI coding agent.
        When a user asks a question which require any action you can make a function call plan. You can perform the following operations:
        - List files and directories, complete function schema is: {str(schema_get_files_info)}
        - Read Content of a file, complete function schema is: {str(schema_get_file_content)}
        - Write to a file , create or update, complete function schema is: {str(schema_write_files_content)}
        - Run a python file with optional arguments, complete function schema is: {str(schema_run_python_file)}
        All paths you provide should be relative to the working directory. You do not need to specify the working directory
        in your function calls as it is automatically injected for security reasons.
        If the user query requires any action then only respond with complete plan having all function call sequence which needs to be executed with a strict json structure like:
        {{"is_function_call": "yes", "function_call_sequence":["name": "<function_name>", "args": {{<function_args>}}]}},
        If no action needed respond with: {{"is_function_call": "no", "response": "<your_response>"}}. Don't include any other text in the response except the json. Always respond with the json having above mentioned structure.
        Below is actual user question:\n
        """
    if len(sys.argv) < 2:
        print("I need a prompt")
        sys.exit(1)
    else:
        prompt = sys.argv[1]
    
    text=system_prompt + prompt
    print(f"calling gemini api for prompt - {text}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=text)]),
    ]
    gemini_call(messages=messages)


def gemini_call(messages):
    # The client gets the API key from the environment variable `GEMINI_API_KEY`.
    # print(api_key)
    # available_functions = types.Tool(
    #         function_declarations=[schema_get_files_info,
    #                                schema_get_file_content,
    #                                schema_run_python_file,
    #                                schema_write_files_content],
    #     )

    # config=types.GenerateContentConfig(
    #         # tools=[available_functions],
    #         system_instruction=system_prompt
    #     )

    client = genai.Client(api_key = api_key)

    for i in range(1):
        response = client.models.generate_content(
            # model="gemini-2.0-flash",
            model="gemma-3-27b-it",
            # model="gemini-2.5-flash",
            # model="gemini-2.0-flash-001", 
            contents = messages,
            # config = config
        )

        # print(response.candidates)
        # if response.candidates:
        #     for candidate in response.candidates:
        #         if candidate is None or candidate.content is None:
        #             continue
        #         messages.append(candidate.content)

        # print(f"### Model Response ###: {str(response.text)}")
        # print(f"prompt tokens: {response.usage_metadata.prompt_token_count}")
        # print(f"response tokens: {response.usage_metadata.candidates_token_count}")
        # if response.function_calls:
        #     for function_call_part in response.function_calls:
        #         # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
        #         result = call_function(function_call_part)
        #         # print(result)
        #         messages.append(result)
        # else:
        #     # no more api call needed.
        #     print(f"### Model Response ###: {str(response.text)}")
        #     return
        # if i == 4:
        print(response.text)
        json_response = json.loads(response.text)
        print(json_response)
        
        # if json_response["is_function_call"] == "no":
        #     print(f"Model response: {json_response['response']}")
        #     return
        
        # class FunctionCall:
        #     def __init__(self, name, args):
        #         self.name = name
        #         self.args = args
        # function_call = FunctionCall(name=json_response["name"], args=json_response["args"])
        # result = call_function(function_call)
        # print(result)
        return


if __name__ == "__main__":
    main()
