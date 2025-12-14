import os
from pdf_core.operation_split import split_pdf, validate_pdf_path
from operation_cli.output_utils import get_output_path


def parse_page_input(user_input: str):
    """
    Parses user input into list[list[int]] or None.

    Examples:
    - "all" -> None
    - "1-3" -> [[1,2,3]]
    - "1-3,5-6" -> [[1,2,3], [5,6]]
    - "1,3,5" -> [[1], [3], [5]]
    """

    user_input = user_input.strip().lower()

    if user_input == "all":
        return None

    groups = []
    parts = user_input.split(",")

    for part in parts:
        part = part.strip()

        if "-" in part:
            start, end = part.split("-")
            start, end = int(start), int(end)

            if start > end:
                raise ValueError("Invalid range: start > end")

            groups.append(list(range(start, end + 1)))
        else:
            page = int(part)
            groups.append([page])

    return groups


def split_pdf_cli():
    input_pdf = input("Enter PDF path to split: ").strip()
    input_pdf = os.path.abspath(os.path.expanduser(input_pdf))

    if not validate_pdf_path(input_pdf):
        print("Invalid PDF path.")
        return

    print("\nSplit options:")
    print("  all          → split every page")
    print("  1-3          → pages 1 to 3")
    print("  1-3,5-6      → multiple ranges")
    print("  1,3,5        → individual pages")

    user_input = input("\nEnter split pattern: ").strip()

    try:
        pages = parse_page_input(user_input)
    except Exception as e:
        print(f"Invalid input: {e}")
        return

    # Create output directory (split gets its own folder)
    output_dir = os.path.dirname(get_output_path("split_dummy.pdf"))
    output_dir = os.path.join(output_dir, "split_output")
    os.makedirs(output_dir, exist_ok=True)

    try:
        split_pdf(input_pdf, pages, output_dir)
        print(f"Split PDFs saved in: {output_dir}")
    except Exception as e:
        print(f"Error while splitting PDF: {e}")



if __name__ == "__main__":
    split_pdf_cli()
