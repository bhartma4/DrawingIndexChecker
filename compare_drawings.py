import pdfplumber
import pandas as pd
import re
import os

def extract_from_pdfs(folder_path):
    # Create a variable to hold the set
    drawing_numbers = set()
    # Loop through the .pdf file in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(".pdf"):
                full_path = os.path.join(folder_path, filename)
                with pdfplumber.open(full_path) as pdf:
                     for page in pdf.pages:
                          text = page.extract_text()
                          if text:
                               pattern = r"[A-Z][A-Z\-]\d{3}"
                               matches = re.findall(pattern, text)
                               return drawing_numbers.update(matches)
    # Return the set
    return drawing_numbers

# Read and then extract data from column index 0, then return as a set
def extract_from_excel(file_path):
    # Read the Excel file from the file path
    df = pd.read_excel(file_path)
    # Read all rows, and then column at index 0
    column_data = df.iloc[:,0]
    # Return the extracted column as a set
    return set(column_data.tolist())
    

def compare_drawings(pdf_set, excel_set):
    pass