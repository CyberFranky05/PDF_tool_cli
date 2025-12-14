from pdf_core.operation_merge import merge_pdfs , validate_pdf_path
from operation_cli.output_utils import get_output_path
import os



def merge_pdfs_cli():
    main_pdf = input("Enter main PDF path: ").strip()
    main_pdf = os.path.abspath(os.path.expanduser(main_pdf))

    if not validate_pdf_path(main_pdf):
        print("Invalid main PDF.")
        return

    count = int(input("How many PDFs to merge? "))
    pdfs = []

    for _ in range(count):
        p = input("Enter PDF path: ").strip()
        p = os.path.abspath(os.path.expanduser(p))

        if validate_pdf_path(p):
            pdfs.append(p)
        else:
            print("Skipping invalid PDF.")


    
    
    output_path = get_output_path("merged.pdf")
    merge_pdfs(main_pdf, pdfs,output_path)
    print("Merged PDF saved as merged.pdf")

if __name__ == "__main__":
    merge_pdfs_cli()

