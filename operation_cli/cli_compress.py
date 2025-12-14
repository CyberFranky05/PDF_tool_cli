import os
from pdf_core.operation_compress import compress_pdf, validate_pdf_path
from operation_cli.output_utils import get_output_path


def compress_pdf_cli():
    input_pdf = input("Enter PDF path to compress: ").strip()
    input_pdf = os.path.abspath(os.path.expanduser(input_pdf))

    if not validate_pdf_path(input_pdf):
        print("Invalid PDF path.")
        return

    output_path = get_output_path("compressed.pdf")

    try:
        compress_pdf(input_pdf, output_path)
        print(f"Compressed PDF saved at: {output_path}")
    except Exception as e:
        print(f"Error while compressing PDF: {e}")



if __name__ == "__main__":
    compress_pdf_cli()
