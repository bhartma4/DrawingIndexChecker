import fitz
import pandas as pd
import re
import streamlit as st

def extract_from_pdfs(uploaded_files):
    drawing_numbers = set()
    pattern = r"\b[A-Z][A-Z\-]\d{3}\b"
    for uploaded_file in uploaded_files:
        with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
            for page in doc:
                blocks = page.get_text("blocks")
                for block in blocks:
                    text = block[4].strip()
                    if re.fullmatch(pattern, text):
                        drawing_numbers.add(text)
    return drawing_numbers

def extract_from_csv(uploaded_file):
    df = pd.read_csv(uploaded_file, usecols=[0], on_bad_lines='skip')
    column_data = df.iloc[:, 0].dropna()
    pattern = r"\b[A-Z][A-Z\-]\d{3}\b"
    filtered = [val for val in column_data if re.fullmatch(pattern, str(val).strip())]
    return set(filtered)

def compare_drawings(pdf_set, excel_set):
    in_excel_not_pdf = excel_set - pdf_set
    in_pdf_not_excel = pdf_set - excel_set
    return in_excel_not_pdf, in_pdf_not_excel

st.title("Drawing Index to PDF Checker")
upload_csv = st.file_uploader("Index CSV File", type=["csv"])
upload_pdf = st.file_uploader("PDF Drawing Set", accept_multiple_files=True, type="pdf")

if st.button("Run Comparison"):
    if upload_pdf and upload_csv:
        try:
            pdf_drawings = extract_from_pdfs(upload_pdf)
            st.write("PDF drawings found:", sorted(pdf_drawings))
            excel_drawings = extract_from_csv(upload_csv)
            st.write("CSV drawings found:", sorted(excel_drawings))
            missing_from_pdf, missing_from_excel = compare_drawings(pdf_drawings, excel_drawings)
            st.subheader("In Excel but missing from PDFs:")
            st.write(sorted(missing_from_excel))
            st.subheader("In PDFs but missing from Excel:")
            st.write(sorted(missing_from_pdf))
        except Exception as e:
            st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please upload both PDFs and a CSV file before running!")