from functions.write_file import write_file

print("Result for 'lorem.txt':")
result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")

print("")

print("Result for 'morelorem.txt' in pkg:")
result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")

print("")

print("Result for invalid location:")
result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")