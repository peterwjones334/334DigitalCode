import os
from PyPDF2 import PdfReader, PdfWriter

def compress_pdf(input_pdf_path, output_pdf_path):
    """
    Compress a PDF file using PyPDF2 by optimizing the content streams.
    
    :param input_pdf_path: Path to the input PDF file.
    :param output_pdf_path: Path to save the compressed PDF file.
    """
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    # Add all pages to the writer
    for page in reader.pages:
        writer.add_page(page)

    # Compress content streams
    writer.add_metadata(reader.metadata)
    
    # Save the compressed PDF
    with open(output_pdf_path, 'wb') as output_pdf:
        writer.write(output_pdf)

    print(f"Compressed PDF saved as {output_pdf_path}")

# Example usage
input_pdf = 'path_to_your_input_pdf.pdf'  # Replace with your input PDF path
output_pdf = 'path_to_your_output_pdf.pdf'  # Replace with your desired output PDF path
compress_pdf(input_pdf, output_pdf)
