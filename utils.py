import os
import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader

# Load secret keys from a local .env file once when the app starts.
load_dotenv()


# Find a key in the environment or Streamlit deployment secrets.
def get_key(name):
    # Check the environment loaded from .env first.
    value = os.getenv(name)
    if value:
        return value

    # Deployment secrets are the second place to look.
    try:
        value = st.secrets[name]
    except Exception:
        value = None

    # Missing keys use the exact friendly E6 wording.
    if not value:
        raise Exception(f"A required API key is missing. Open your .env file, add {name}, and restart the app.")
    return value


# Read uploaded PDF bytes from memory and return clean resume text.
def read_resume(uploaded_file):
    try:
        # Checking both the name and the PDF reader is the safest PDF check.
        file_name = getattr(uploaded_file, "name", "")
        if not file_name.lower().endswith(".pdf"):
            raise Exception("That file is not a PDF. Please upload your resume as a .pdf file.")

        # Reading the in-memory upload is enough; the app never saves this file.
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

        # Add a blank line between pages to keep text easy for the AI to read.
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        text = "\n\n".join(pages).strip()
    except Exception as e:
        # PDF read failures use E5 unless the code already found E3.
        if "not a PDF" in str(e):
            raise
        raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

    # A short result is probably a scanned image or an empty PDF.
    if len(text) < 100:
        raise Exception("I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text.")

    # Keep the AI prompt small while preserving the main resume content.
    return text[:6000]


# Remove line breaks, collapse spaces, and cut text to a safe length.
def clean_one_line(text, max_length):
    # Flatten the text so instructions cannot add extra prompt lines.
    value = " ".join(str(text).split())
    if len(value) > max_length:
        value = value[:max_length]
    return value
