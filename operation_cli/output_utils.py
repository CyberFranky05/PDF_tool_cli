from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent.parent


OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok = True)



def get_output_path(filename: str) -> str:

    """
    Returns an absolute path inside the output directory.
    Ensures consistent output location for all operations.
    """

    return str(OUTPUT_DIR / filename)


