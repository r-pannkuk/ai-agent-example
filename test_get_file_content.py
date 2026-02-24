from functions.get_file_content import get_file_content

print("Result for 'main.py':")
result = get_file_content("calculator", "main.py")

print("")

print("Result for 'calculator.py' in pkg:")
result = get_file_content("calculator", "pkg/calculator.py")

print("")

print("Result for invalid location:")
result = get_file_content("calculator", "/bin/cat")

print("")

print("Result for invalid file:")
result = get_file_content("calculator", "pkg/does_not_exist.py")

print("")

print("Result for parent directory:")
result = get_file_content("calculator", "../")

print("")

print("Result for lorem ipsum file:")
result = get_file_content("calculator", "lorem.txt")
