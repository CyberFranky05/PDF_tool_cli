from pikepdf import Pdf 
import os


def validate_pdf_path(path:str) -> bool:
    return os.path.isfile(path) and path.lower().endswith(".pdf")


def compress_pdf(input_pdf_path: str , output_pdf_path: str):
    """
    Compress a PDF by optimizing its internal structure.
    This provides light compression suitable for offline mode.
    """

    if not validate_pdf_path(input_pdf_path):
        raise ValueError("Invalid PDF path")

    with Pdf.open(input_pdf_path) as pdf:
        pdf.save(
            output_pdf_path
        )



if __name__ =="__main__":
    compress_pdf("sample.pdf" , "output.pdf")
