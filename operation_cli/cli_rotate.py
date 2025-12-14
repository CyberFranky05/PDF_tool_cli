import  os
from pdf_core.operation_rotate import rotate_pdf , validdate_pdf_path
from operation_cli.output_utils import get_output_path 

ROTATION_OPTIONS = {
    "1": 90 ,
    "2": 180,
    "3":270
}


def show_rotation_menu():
    print("\nChoose rotation angle:")
    print("1. Rotate 90")
    print("2. Rotate 180")
    print("3 Rotate 270")



def rotate_pdf_cli():
    input_pdf = input("Enter PDF path to rotate: ").strip()
    input_pdf = os.path.abspath(os.path.expanduser(input_pdf))
    

    if not validdate_pdf_path(input_pdf):
        print("Invalid PDF path.")
        return

    show_rotation_menu()
    choice = input("Enter your choice(1/2/3): ").strip()


    if choice not in ROTATION_OPTIONS:
        print("Invalid choice. rotation cancelled.")
        return

    angle = ROTATION_OPTIONS[choice]
    output_path = get_output_path("rotated.pdf")

    try:
        rotate_pdf(input_pdf , angle , output_path)
        print(f"Rotated PDF saved at: {output_path}")

    except Exception as e:
        print(f"Error while rotating PDF: {e}")



if __name__ =="__main__":
    rotate_pdf_cli()

