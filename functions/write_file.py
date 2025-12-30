import os

from google.genai import types

from config import MAX_CHARS

def write_file(working_directory, file_path, content):
    try:         
        abs_working_dir = os.path.abspath(working_directory) #get the absolute path of the working_directory
        target = os.path.normpath(os.path.join(abs_working_dir, file_path)) #Construct the full path to the target file
        valid_target_dir = os.path.commonpath([abs_working_dir, target]) == abs_working_dir #check if target falls within the absolute working_directory path
        if valid_target_dir == False: #if the target file does not fall within the working directory, return an error string
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target): #if target is dir return an error string
                return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target), exist_ok=True) #create file if not exist already
        with open(target, "w") as f: # open file to wirte
            if f.write(content): #overwrite file with content
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e: #catch if any errors are raised by the standard library functions
        return f"Error listing files: {e}"
    
#schema for this function
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to file",
    parameters=types.Schema(
        required=["file_path","content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String of what need to be put into file",
            ),
        },
    ),
)