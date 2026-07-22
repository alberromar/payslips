from pathlib import Path
import pdfplumber

folder = Path("pdf")
# Path to your PDF file
pdf_path =  folder / "01 Lønseddel Ørsted lønsedler.PDF"

# Open and parse the PDF
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        print(text)  # Print the extracted text
