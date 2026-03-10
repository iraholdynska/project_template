def output_to_console(text):
    """
    Print text to the console.

    Args:
        text(str): Text that will be displayed in the console.

    Returns:
        None
    """
    print(text)

def write_to_file_builtin(file_path, text):
    """
    Writing text to a file (at the end) using Python functions.

    Args:
        file_path(str): Path to the file where text will be written.
        text(str): Text that will be written to the file.

    Returns:
        None

    Raises:
        IOError: If an error occurs while writing to the file.
    """
    with open(file_path, "a") as file:
        file.write(text + "\n")