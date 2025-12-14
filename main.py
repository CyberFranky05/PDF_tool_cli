import os
import sys
from operation_cli.cli_merge import merge_pdfs_cli
from operation_cli.cli_rotate import rotate_pdf_cli
from operation_cli.cli_compress import compress_pdf_cli
from operation_cli.cli_split import split_pdf_cli

def display_menu():
    """Display the main menu."""
    print("\n" + "="*40)
    print("PDF Processing Tool")
    print("="*40)
    print("1. Merge PDFs")
    print("2. Rotate PDF")
    print("3. Split PDF")
    print("4. Compress PDF")
    print("0. Exit")
    print("="*40)

def main():
    """Main Funtion for PDF Processing Tool"""
    print("Welcome to PDF Processing Tool!")

    while True:
        display_menu()
        choice = input("\nEnter your choice").strip()

        match choice:
            case "1":
                """"Merging PDF"""
                merge_pdfs_cli()

            case "2":
                """"Rotating PDF"""
                rotate_pdf_cli()
            
            case "3":
                """"Split PDF"""
                split_pdf_cli()


            case "4":
                """"Compress PDF"""
                compress_pdf_cli()
            
            case "0":
                print("\nExiting PDF Processing Tool. Goodbye!")
                sys.exit(0)

            case _:
                print("\nInvalid choice. Please try again.")




if __name__ == "__main__":
    main()


