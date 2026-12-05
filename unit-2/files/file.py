
from pathlib import Path

"""Examples of writing, reading, and positioning within text files."""

generated_dir = Path(__file__).resolve().parent / "files-generated"
generated_dir.mkdir(parents=True, exist_ok=True)
notes_file = generated_dir / "notes.txt"
demo_file = generated_dir / "demo.txt"

# file = open("file.txt", "w",encoding="utf-8")
# file.write("Hello, World!\n")
# file.write("Marks: 95\n")
# file.write("Subject: Python")

# file = open("students.txt", "w", encoding="utf-8")

# names = [
#     "Alex\n",
#     "John\n",
#     "David\n"
# ]

# file.writelines(names)

# file.close()
# file.close()



# file = open('students.txt' , 'r' , encoding='utf-8')


# for line in file: 
#     print(line.strip())

# file.close()

# file = open("student.txt", "a", encoding="utf-8")

# file.write("\nSemester: 5")

# file.close()


# Write data
# with notes_file.open("w", encoding="utf-8") as file:
#     file.write("Python Programming\n")

# # Append data
# with notes_file.open("a", encoding="utf-8") as file:
#     file.write("File Handling\n")

# # Read data
# with notes_file.open("r", encoding="utf-8") as file:
#     print(file.read())

    
# open() creates or replaces a text file in write mode.
with demo_file.open("w", encoding="utf-8") as file:
    file.write("ABCDEFGHIJ")

# read() returns the requested number of characters.
# tell() reports the current character position.
# seek() moves the cursor back to a chosen position.
with demo_file.open("r", encoding="utf-8") as file:
    print(file.read(3))
    print(file.tell())
    file.seek(0)
    print(file.read(5))
    print(file.tell())