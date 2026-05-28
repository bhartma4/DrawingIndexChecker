# Purpose

The intent of this script is to ingest a PDF drawing set and also an Excel file, extract the drawing numbers, and then make a comparison to find discrepancies.

## 3 Stages of the script:

1. READ PDFs → extract drawing numbers → store in a set
2. READ Excel → extract drawing numbers → store in a set
3. COMPARE the two sets → report the differences

## Tools used:

- pdfplumber - Reads and pulls raw data from the PDFs
- pandas - tabular data library for reading the Excel file
- re - Pythons regex model, search for drawing numbers

## The Regex Pattern

- 1 capital letter
- another capital letter or a dash
- exactly 3 digits

This regrex is: \[A-Z]\[A-Z\\-]\\d{3}

- \[A-Z] = Any single capital letter
- \[A-Z\\-] = A capital letter or a dash
- \\d{3} = Exactly 3 digits

## Regex Purpose

Uses Python sets for the comparison. A set is like a list but only holds unique values. One set can be subtracted from another.

## File Structure

- compare_drawings.py ← the main script
- /pdfs/ ← folder for the PDF files
- drawings_list.xlsx ← Excel file

## Libraries Installed

- pip install pdfplumber pandas openpyxl
- (openpyxl is what pandas uses under the hood to read .xlsx files)
