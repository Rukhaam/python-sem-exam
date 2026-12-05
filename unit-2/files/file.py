"""Write, append, read, and move through text files."""

from pathlib import Path


def main():
    """Run this lesson's examples when the file is executed directly."""
    # resolve() gets the full path; parent gets this script's folder.
    generated_dir = Path(__file__).resolve().parent / "files-generated"

    # mkdir() creates the output folder. parents=True creates missing parent folders;
    # exist_ok=True allows the folder to exist already.
    generated_dir.mkdir(parents=True, exist_ok=True)
    notes_file = generated_dir / "notes.txt"
    names_file = generated_dir / "students.txt"
    demo_file = generated_dir / "demo.txt"

    # open("w") creates or replaces a file. UTF-8 controls how text is stored.
    # with closes the file automatically, even if an error occurs inside the block.
    with notes_file.open("w", encoding="utf-8") as file:
        # write() writes one string; include \n when a new line is needed.
        file.write("Python Programming\n")

    # "a" appends text to the end instead of replacing existing contents.
    with notes_file.open("a", encoding="utf-8") as file:
        file.write("File Handling\n")

    # "r" opens an existing file for reading; read() returns its contents as text.
    with notes_file.open("r", encoding="utf-8") as file:
        print(file.read())

    with names_file.open("w", encoding="utf-8") as file:
        # writelines() writes each string as supplied; it does not add newlines.
        file.writelines(["Alex\n", "John\n", "David\n"])

    with names_file.open("r", encoding="utf-8") as file:
        # Iterating over a text file reads one line at a time.
        for line in file:
            # strip() removes leading and trailing whitespace, including newlines.
            print(line.strip())

    with demo_file.open("w", encoding="utf-8") as file:
        file.write("ABCDEFGHIJ")

    with demo_file.open("r", encoding="utf-8") as file:
        # read(3) reads at most three characters and advances the file position.
        print(file.read(3))
        # tell() returns a position marker, not generally a character count.
        print(file.tell())
        # seek(0) returns to the beginning so we can read the same text again.
        file.seek(0)
        print(file.read(5))
        print(file.tell())


# This guard prevents prompts, printing, and file writes when importing the lesson.


if __name__ == "__main__":
    main()
