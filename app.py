import PyPDF2
from pdf2image import convert_from_path
import pytesseract

print("APP STARTED")

file_path = "sample.pdf"

# -----------------------------
# STEP 1: Try normal PDF text extraction
# -----------------------------
file = open(file_path, "rb")
reader = PyPDF2.PdfReader(file)

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

# -----------------------------
# STEP 2: If text is empty → use OCR
# -----------------------------
if not text.strip():
    print("Using OCR... (image-based PDF detected)")

    pages = convert_from_path(file_path)

    for page in pages:
        text += pytesseract.image_to_string(page)

# -----------------------------
# FINAL OUTPUT
# -----------------------------
print("\n--- RESUME TEXT START ---\n")
print(text)
print("\n--- RESUME TEXT END ---\n")