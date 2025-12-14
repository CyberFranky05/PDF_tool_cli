from pikepdf import Pdf
import os

def validate_pdf_path(path: str) -> bool:
    return os.path.isfile(path) and path.lower().endswith(".pdf")


def merge_pdfs(main_pdf_path: str, other_pdf_paths: list[str], output_path: str):
    pdf = Pdf.open(main_pdf_path)

    for file_path in other_pdf_paths:
        with Pdf.open(file_path) as merging_pdf:
            pdf.pages.extend(merging_pdf.pages)

    pdf.save(output_path)



if __name__ == "__main__":
    merge_pdfs()

