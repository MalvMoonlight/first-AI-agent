import os

from google.genai import types

from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:         
        abs_working_dir = os.path.abspath(working_directory) #get the absolute path of the working_directory
        target = os.path.normpath(os.path.join(abs_working_dir, file_path)) #Construct the full path to the target file
        valid_target_dir = os.path.commonpath([abs_working_dir, target]) == abs_working_dir #check if target falls within the absolute working_directory path
        if valid_target_dir == False: #if the target file does not fall within the working directory, return an error string
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target): #if target is not file return an error string
                return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target, "r") as f: # read file
            content = f.read(MAX_CHARS)
            if f.read(1): # After reading the first MAX_CHARS check if there are more
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content  
    except Exception as e: #catch if any errors are raised by the standard library functions
        return f"Error listing files: {e}"

#schema for this function
schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Provide file content up to max character limit: {MAX_CHARS}",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)