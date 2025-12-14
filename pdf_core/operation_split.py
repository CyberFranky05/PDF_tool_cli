from pikepdf import Pdf
import os


def validate_pdf_path(path: str) -> bool:
    return os.path.isfile(path) and path.lower().endswith(".pdf")


def split_pdf(input_pdf_path: str, pages: list[list[int]] | None, output_dir: str):
    if not validate_pdf_path(input_pdf_path):
        raise ValueError("Invalid PDF path")

    os.makedirs(output_dir, exist_ok=True)

    with Pdf.open(input_pdf_path) as pdf:
        total_pages = len(pdf.pages)

        if pages is None:
            # Split all pages
            for i in range(total_pages):
                new_pdf = Pdf.new()
                new_pdf.pages.append(pdf.pages[i])
                output_path = os.path.join(output_dir, f"page_{i + 1}.pdf")
                new_pdf.save(output_path)
            return

        # Custom page groups
        for idx, group in enumerate(pages, start=1):
            new_pdf = Pdf.new()

            for page_num in group:
                if page_num < 1 or page_num > total_pages:
                    raise ValueError(f"Page number {page_num} out of range")

                new_pdf.pages.append(pdf.pages[page_num - 1])

            output_path = os.path.join(output_dir, f"split_{idx}.pdf")
            new_pdf.save(output_path)
