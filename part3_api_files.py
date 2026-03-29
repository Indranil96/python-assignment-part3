# -------------------------------
# Part 3: File Handling & Exception Handling
# -------------------------------

try:
    # Writing to file
    with open("python_notes.txt", "w") as f:
        f.write("Python is easy to learn.\n")
        f.write("It is widely used in Data Science.\n")
        f.write("File handling is important in Python.\n")

    print("File written successfully.")

    # Reading from file
    with open("python_notes.txt", "r") as f:
        content = f.read()
        print("\nFile Content:\n")
        print(content)

except Exception as e:
    print("An error occurred!")

    # Writing error to log file
    with open("error_log.txt", "w") as f:
        f.write(str(e))