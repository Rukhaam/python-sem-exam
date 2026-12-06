"""Write, append, read, and revisit sections of text files.

Definitions
    A file mode tells Python how to open a file. Text mode works with strings
    by decoding and encoding bytes. A context manager (with) closes the file
    when its block finishes. The file position marks where reading resumes.

Use cases
    Save notes, process a line-by-line report, or reread the start of a file.
    This lesson creates or replaces sample files in files-generated next to
    the script.
"""

from pathlib import Path


def main():
    """Demonstrate write, append, line iteration, and positioning in text files."""
    # Build paths relative to the script so they work from any working directory.
    generated_dir = Path(__file__).resolve().parent / "files-generated"

    # Create any missing parent folders and allow the directory to exist already.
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

    # "r" opens an existing file for reading. read() returns its contents as text.
    with notes_file.open("r", encoding="utf-8") as file:
        print(file.read())

    with names_file.open("w", encoding="utf-8") as file:
        # Include a newline in each string to put it on a separate line.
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
        # tell() returns a position marker that can be passed back to seek().
        print(file.tell())
        # seek(0) returns to the beginning so we can read the same text again.
        file.seek(0)
        print(file.read(5))
        print(file.tell())


if __name__ == "__main__":
    main()
