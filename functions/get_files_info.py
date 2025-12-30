import os

from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory) #get the absolute path of the working_directory
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory)) #Construct the full path to the target directory
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir #check if target_dir falls within the absolute working_directory path
        if valid_target_dir == False: #if the target directory does not fall within the working directory, return an error string
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir): #if target_dir is not directory return an error string
            return f'Error: "{directory}" is not a directory'
        files_info = []
        for filename in os.listdir(target_dir): #Iterate over the items in the target directory
            filepath = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(filepath) #check if directory
            file_size = os.path.getsize(filepath) #check size
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            ) #add information to list
        return "\n".join(files_info)
    except Exception as e: #catch if any errors are raised by the standard library functions
        return f"Error listing files: {e}"

#schema for this function
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)