import os, sys

#current = os.path.dirname(os.path.realpath(__file__)) #Getting the name of the directory where the this file is present.
#parent = os.path.dirname(current) #Getting the parent directory name where the current directory is present.
#sys.path.append(parent) # adding the parent directory to the sys.path.

sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))) #ALL abowe in ONE

from config.py import *

def get_file_content(working_directory, file_path):
    try:         

        abs_working_dir = os.path.abspath(working_directory) #get the absolute path of the working_directory
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path)) #Construct the full path to the target directory
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir #check if target_dir falls within the absolute working_directory path
        if valid_target_dir == False: #if the target directory does not fall within the working directory, return an error string
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir): #if target_dir is not directory return an error string
                return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_path, "r") as f:
            content = f.read(MAX_CHARS)

    except Exception as e: #catch if any errors are raised by the standard library functions
        return f"Error listing files: {e}"