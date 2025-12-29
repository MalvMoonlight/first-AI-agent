import os, subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory) #get the absolute path of the working_directory
        target = os.path.normpath(os.path.join(abs_working_dir, file_path)) #Construct the full path to the target file
        valid_target_dir = os.path.commonpath([abs_working_dir, target]) == abs_working_dir #check if target falls within the absolute working_directory path
        if valid_target_dir == False: #if the target file does not fall within the working directory, return an error string
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target): #if target is not file return an error string
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target]
        if args is not None:
            command.extend(args)
        result = subprocess.run(command, cwd=os.path.dirname(target), text=True, timeout=30, capture_output=True)
        output = ""
        if result.returncode != 0:
            output+= f"Process exited with code {result.returncode}"
        if result.stdout is not None:
            output+= f" STDOUT: {result.stdout}"
        if result.stderr is not None:
            output+= f" STDERR: {result.stderr}"
        if result.stdout is None and result.stderr is None:
            output+= f" No output produced"
        return output 
    except Exception as e: #catch if any errors are raised by the standard library functions
        return f"Error: executing Python file: {e}"
           
    