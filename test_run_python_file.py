from functions.run_python_file import run_python_file

# testing run_python_file function
def main():
    result = run_python_file("calculator", "main.py")
    print("should print the calculator's usage instructions:")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("should run the calculator... which gives a kinda nasty rendered result:")
    print(result)
    print("")

    result = run_python_file("calculator", "tests.py")
    print("should run the calculator's tests successfully:")
    print(result)
    print("")

    result = run_python_file("calculator", "../main.py")
    print("this should return an error:")
    print(result)
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    print("this should return an error:")
    print(result)
    print("")

    result = run_python_file("calculator", "lorem.txt")
    print("this should return an error:")
    print(result)
    print("")


main()