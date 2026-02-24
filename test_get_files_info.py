from functions.get_files_info import get_files_info

print("Result for current directory:")
result = get_files_info("calculator", ".")

print("")

print("Result for 'pkg' directory:")
result = get_files_info("calculator", "pkg")

print("")

print("Result for non-existent directory:")
result = get_files_info("calculator", "/bin")

print("")

print("Result for parent directory:")
result = get_files_info("calculator", "../")