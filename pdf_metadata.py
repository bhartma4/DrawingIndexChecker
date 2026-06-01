import fitz
import os
import glob
import re
import csv
from collections import defaultdict

import tkinter as tk
from tkinter import filedialog

# Hide the main empty tkinter window
root = tk.Tk()
root.withdraw()

# Pop up a window asking the user to select the PDF folder
print("Please select the folder containing your PDFs...")
folder_path = filedialog.askdirectory(title="Select PDF Folder")

# Pop up a window asking the user to select the Master CSV
print("Please select your Master CSV file...")
csv_path = filedialog.askopenfilename(title="Select Master CSV", filetypes=[("CSV Files", "*.csv")])

regex_pattern = re.compile(r'\b(?!FY|PN|VOL|DWG)([A-Z]{1,4}\s?[-_. ]?\s?\d{1,4}[A-Z]?)\b', re.IGNORECASE)

def extract_from_bookmarks(directory, pattern):
    """Extracts sheet numbers and tracks every location using a dictionary."""
    # defaultdict(list) allows us to easily append multiple locations to one sheet number
    pdf_dict = defaultdict(list)
    total_bookmarks_read = 0
    
    search_pattern = os.path.join(directory, "*.pdf")
    pdf_files = glob.glob(search_pattern)
    
    if not pdf_files:
        print("No PDFs found.")
        return pdf_dict, total_bookmarks_read

    print(f"Scanning {len(pdf_files)} PDFs for bookmarks...")

    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        try:
            doc = fitz.open(pdf_path)
            toc = doc.get_toc() 
            
            if not toc:
                continue
                
            for item in toc:
                title = item[1]
                page_num = item[2]
                
                if page_num < 1:
                    continue
                    
                record_name = f"{filename} (Page {page_num})"
                match = pattern.search(title)
                
                if match:
                    sheet_number = match.group(1).upper().strip()
                    pdf_dict[sheet_number].append(record_name)
                else:
                    pdf_dict[title.strip().upper()].append(record_name)
                    
                total_bookmarks_read += 1
                
            doc.close()
        except Exception as e:
            print(f"Failed to process {filename}. Error: {e}")
            
    return pdf_dict, total_bookmarks_read

def extract_from_csv(file_path):
    """Extracts sheet numbers from the CSV into a basic list."""
    csv_list = []
    print("Reading CSV Master Index...")
    
    try:
        with open(file_path, mode='r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0].strip(): 
                    sheet_num = row[0].strip().upper()
                    if sheet_num not in ["SHEET NUMBER", "DRAWING NUMBER", "SHEET"]:
                        csv_list.append(sheet_num)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        
    return csv_list

# --- EXECUTION ---

# Get our datasets
pdf_data_dict, total_pdf_count = extract_from_bookmarks(folder_path, regex_pattern)
csv_data_list = extract_from_csv(csv_path)

# Convert to sets strictly for the fast missing/mismatch math
pdf_unique_keys = set(pdf_data_dict.keys())
csv_unique_keys = set(csv_data_list)

missing_in_pdf = csv_unique_keys - pdf_unique_keys
missing_in_csv = pdf_unique_keys - csv_unique_keys

# Filter our dictionary to find any sheet that has more than 1 location attached to it
pdf_duplicates = {sheet: locations for sheet, locations in pdf_data_dict.items() if len(locations) > 1}

print("\n" + "="*50)
print("QA/QC DIAGNOSTIC REPORT")
print("="*50)

print(f"\nTotal Sheets Listed in CSV: {len(csv_data_list)}")
print(f"Total Bookmarks Read in PDFs: {total_pdf_count}")

print("\n*** 1. DUPLICATE SHEETS IN PDFs ***")
if pdf_duplicates:
    for sheet, locations in sorted(pdf_duplicates.items()):
        print(f"\n  -> {sheet} appears {len(locations)} times:")
        for loc in locations:
            print(f"       - {loc}")
else:
    print("  -> None! No duplicate sheet numbers found in the PDFs.")

print("\n*** 2. SHEETS IN CSV BUT MISSING FROM PDFs ***")
if missing_in_pdf:
    for sheet in sorted(missing_in_pdf):
        print(f"  -> {sheet}")
else:
    print("  -> None! All CSV sheets are present in the PDFs.")

print("\n*** 3. SHEETS IN PDFs BUT MISSING FROM CSV ***")
if missing_in_csv:
    for sheet in sorted(missing_in_csv):
        print(f"  -> {sheet}")
else:
    print("  -> None! All PDF sheets are present in the CSV.")
    
print("\n" + "="*50 + "\n")

input("Press Enter to close this window...")