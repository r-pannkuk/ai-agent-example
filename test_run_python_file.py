from functions.run_python_file import run_python_file

print("Result for 'main.py':")
result = run_python_file("calculator", "main.py")
print(result)

print("")

print("Result for 'main.py' with arguments '3 + 5':")
result = run_python_file("calculator", "main.py", args=["3 + 5"])
print(result)

print("")

print("Result for 'tests.py':")
result = run_python_file("calculator", "tests.py")
print(result)

print("")

print("Result for invalid file location:")
result = run_python_file("calculator", "../main.py")
print(result)

print("")

print("Result for non-existent file:")
result = run_python_file("calculator", "nonexistent.py")
print(result)

print("")

print("Result for file with syntax error:")
result = run_python_file("calculator", "lorem.txt")
print(result)
