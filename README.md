# Drawing Index QA/QC Checker

Tools for comparing a PDF drawing set against a master CSV index to find discrepancies — duplicate sheet numbers, sheets missing from the PDFs, and sheets missing from the index.

---

## pdf_metadata.py

### What it does

Scans a folder of PDF files and reads their bookmark (outline) data to extract sheet numbers. It then reads a master CSV index and compares the two datasets, producing a diagnostic report with three sections:

1. **Duplicate sheets in PDFs** — sheet numbers that appear in more than one bookmark location
2. **Sheets in CSV but missing from PDFs** — index entries with no matching bookmark
3. **Sheets in PDFs but missing from CSV** — bookmarked sheets not listed in the index

### Libraries used

- **PyMuPDF (`fitz`)** — opens PDF files and reads their table of contents / bookmark tree
- **tkinter** — provides file/folder picker dialogs so no command-line paths are needed
- **re** — regex matching to extract sheet numbers from bookmark titles
- **csv** — reads the master index CSV
- **os / glob / collections** — standard library utilities for file scanning and grouping results

### How to run

1. Install the required package:
   ```
   pip install pymupdf
   ```
2. Run the script:
   ```
   python pdf_metadata.py
   ```
3. A dialog will appear asking you to **select the folder containing your PDFs**.
4. A second dialog will ask you to **select your master CSV file** (first column must be sheet numbers).
5. The diagnostic report prints to the terminal when processing is complete.

---

## Drawing_Index_QAQC.html

### What it does

A self-contained browser-based tool that does the same QA/QC comparison as `pdf_metadata.py` — no Python or installation required. You load PDF files and a CSV directly in the browser, and the page processes everything locally (no data is sent to a server). It produces the same three-section report:

1. **Duplicate sheets in PDFs**
2. **Sheets in CSV but missing from PDFs**
3. **Sheets in PDFs but missing from CSV**

### Libraries used

- **PDF.js** (via CDN) — parses PDF files in the browser and reads their bookmark/outline data
- Vanilla JavaScript and HTML/CSS — all logic and UI are built in without any framework

### How to run

1. Open `Drawing_Index_QAQC.html` in any modern web browser (Chrome, Edge, Firefox).
2. Click **"Select PDF Files"** and choose one or more PDF files from your machine.
3. Click **"Select Master CSV Index"** and choose your CSV file (first column must be sheet numbers).
4. Click **"Run QA/QC Comparison"**.
5. Results appear on the page below the button.
