import subprocess
import os

def compress_pdf_with_ghostscript(input_pdf_path, output_pdf_path, quality="screen"):
    """
    Compress a PDF file using Ghostscript.
    
    :param input_pdf_path: Path to the input PDF file.
    :param output_pdf_path: Path to save the compressed PDF file.
    :param quality: Quality level for compression. Options are "screen", "ebook", "printer", "prepress".
    """
    # Ghostscript command to compress the PDF
    gs_command = [
        'gs',
        '-sDEVICE=pdfwrite',
        f'-dPDFSETTINGS=/{quality}',
        '-dCompatibilityLevel=1.4',
        '-dNOPAUSE',
        '-dQUIET',
        '-dBATCH',
        f'-sOutputFile={output_pdf_path}',
        input_pdf_path
    ]

    # Run the command
    subprocess.run(gs_command, check=True)

    print(f"Compressed PDF saved as {output_pdf_path}")

# Example usage
input_pdf = 'path_to_your_input_pdf.pdf'  # Replace with your input PDF path
output_pdf = 'path_to_your_output_pdf.pdf'  # Replace with your desired output PDF path
compress_pdf_with_ghostscript(input_pdf, output_pdf, quality="screen")

# Ghostscript is a powerful tool that can significantly reduce PDF file sizes by optimizing content, images, and fonts. You can use the subprocess module in Python to call Ghostscript for this purpose. 
# On Ubuntu: Install Ghostscript with the following command: sudo apt install ghostscript .
# Ghostscript offers several predefined quality settings that affect the file size and quality of the compressed PDF:
# screen: Low-resolution output, suitable for viewing on screens (most compression).
# ebook: Medium-resolution output, suitable for eBooks.
# printer: High-quality output, suitable for printing.
# prepress: Best quality output, suitable for prepress work (least compression).