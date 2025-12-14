from pikepdf import Pdf 
import os

VALID_ROTATIONS = {90 , 180 , 270}


def validdate_pdf_path(path: str) -> bool:
    return os.path.isfile(path) and path.lower().endswith(".pdf")



def validate_rotation(angle:int) -> bool:
    return angle in VALID_ROTATIONS


def rotate_pdf(input_pdf_path: str, angle :int , output_path : str):

    """
        Rotate all pages of a PDF by the given angle.
    """

    if not validate_rotation(angle):
        raise ValueError("Invalid Angle")


    if not validdate_pdf_path(input_pdf_path):
        raise ValueError("Invalid PDF path")


    pdf = Pdf.open(input_pdf_path)

    for page in pdf.pages:
        current_rotation = page.get("/Rotate" , 0)
        page["/Rotate"] = (current_rotation + angle) %360


    pdf.save(output_path)


if __name__ == "__main__":
    rotate_pdf("sample.pdf" , 90 , "rotated_sample.pdf")
