from functions.write_file import write_file

# testing write_file function
def main():
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Result for current directory:")
    print(result)
    print("")

    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("Result for 'pkg' directory:")
    print(result)
    print("")

    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print("Result for '/bin' directory:")
    print(result)
    print("")

main()