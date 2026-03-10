from app.io.input import input_from_console, read_from_file_builtin, read_from_file_pandas
from app.io.output import output_to_console, write_to_file_builtin


def main():
    console_text = input_from_console()
    file_text_builtin = read_from_file_builtin("data/input.txt")
    file_text_pandas = read_from_file_pandas("data/input.txt")

    output_to_console(console_text)
    output_to_console(file_text_builtin)
    output_to_console(file_text_pandas)

    write_to_file_builtin("data/output.txt", console_text)
    write_to_file_builtin("data/output.txt", file_text_builtin)
    write_to_file_builtin("data/output.txt", file_text_pandas)


if __name__ == "__main__":
    main()