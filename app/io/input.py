import pandas as pd

def input_from_console():
    """
    The function accepts text entered by the user 
    from the console and returns it.

    Returns:
        str: Text entered by the user.
    """
    text = input("Enter text: ")
    return text

def read_frjm_file_builtin(file_path):
    """
    Read text from a file using Python functions.

    Args:
        file_path(str): Path to the file which the text will be read.

    Returns:
        str: Contents of the file as a string.

    Raises:
        FileNotFoundError: If the file doesn't exist.
        IOError: If an error occurs while reading the file.
    """
    with open(file_path, "r") as file:
        return file.read()

def read_from_file_pandas(file_path):
    """
    Read text from a file using the pandas library.

    Args:
        file_path(str): Path to the file which the text will be read.

    Returns:
        str: Contents of the file converted to string format.

    Raises:
        FileNotFoundError: If the file doesn't exist.
        pandas.errors.EmptyDataError: If the file is empty.
    """
    df = pd.read_csv(file_path, header = None)
    return df.to_string(index = False, header = False)
