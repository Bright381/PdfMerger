import os
from pypdf import PdfWriter

MIN_FILES = 2
MAX_FILES = 10


def merge_pdfs(pdf_files, output):
    """
    Merges several PDF files into one.
    """
    with PdfWriter() as writer:
        for pdf in pdf_files:
            writer.append(pdf)

        writer.write(output)


def ensure_pdf(name):
    """
    Appends the .pdf extension if it is missing.
    """
    return name if name.lower().endswith(".pdf") else name + ".pdf"


def checkfile(file):
    """
    Asks again until the file exists.
    """
    file = ensure_pdf(file)

    while not os.path.exists(file):
        file = ensure_pdf(input(f"Error: file '{file}' does not exist. File path:"))

    return file


def checkcount(count):
    """
    Asks again until the count is a whole number from MIN_FILES to MAX_FILES.
    """
    while not count.isdecimal() or not MIN_FILES <= int(count) <= MAX_FILES:
        count = input(f"Enter a whole number from {MIN_FILES} to {MAX_FILES}:")

    return int(count)


def checkname(output_name, output_path):
    """
    Asks again while the name is empty or a file with that name already exists.
    """
    while not output_name.strip() or os.path.exists(os.path.join(output_path, ensure_pdf(output_name))):
        output_name = input("Name is empty or already exists, enter a new name for the output file:")

    return ensure_pdf(output_name)


def checkdir(output_path):
    """
    Creates the output folder if it does not exist.
    """
    if not os.path.exists(output_path):
        os.makedirs(output_path)


def ask_args():
    """
    Asks for the files, output folder and output name, then merges the PDFs.
    """
    count = checkcount(input(f"Number of files to merge ({MIN_FILES}-{MAX_FILES}):"))
    pdf_files = [checkfile(input(f"Path of file {i + 1}:")) for i in range(count)]

    output_path = input("Output folder path:")
    checkdir(output_path)

    output_name = checkname(input("Output file name:"), output_path)

    merge_pdfs(pdf_files, os.path.join(output_path, output_name))
    print("The files were merged.")


if __name__ == "__main__":
    ask_args()
