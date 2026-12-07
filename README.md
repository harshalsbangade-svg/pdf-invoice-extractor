AI Invoice Extractor Pro

AI-powered invoice extraction using OCR and Large Language Models.

AI Invoice Extractor Pro is a Python and Streamlit application that extracts structured information from PDF invoices using PyMuPDF, Tesseract OCR, and AI providers such as Groq and OpenAI.

Features

- Batch PDF Processing: Upload and process multiple invoices.
- Hybrid Extraction: Extract native PDF text or use Tesseract OCR for scanned pages.
- AI-Powered Extraction: Supports Groq and OpenAI models.
- Custom Extraction Schema: Select standard fields or define additional fields.
- Financial Validation: Check subtotal, tax, and total calculations.
- Interactive Dashboard: View invoice metrics and extracted records.
- Editable Results: Correct extracted invoice information.
- Invoice Verification: Compare rendered PDF pages with extracted information.
- Debugging Tools: Inspect raw text, JSON responses, and OCR logs.
- Multiple Exports: Download Excel, CSV, and JSON files.

Extracted Information

Default fields include:

- Invoice Number
- Invoice Date
- Due Date
- Vendor Name
- Vendor Tax ID / GST
- Subtotal
- Tax Amount
- Total Amount
- Currency
- Line Items

Custom fields can also be added through the sidebar.

Technology Stack

Technology| Purpose
Python| Application logic
Streamlit| Web interface
PyMuPDF| PDF text extraction and rendering
Tesseract OCR| Scanned document recognition
pytesseract| Python OCR integration
Groq API| AI extraction
OpenAI API| AI extraction
Pandas| Data processing
OpenPyXL| Excel export

Installation

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd pdf-invoice-extractor

2. Install Python dependencies

pip install -r requirements.txt

3. Install Tesseract OCR

On Ubuntu or Debian:

sudo apt-get update
sudo apt-get install -y tesseract-ocr tesseract-ocr-eng

4. Configure API keys

Create ".streamlit/secrets.toml":

GROQ_API_KEY = "your_groq_api_key"
OPENAI_API_KEY = "your_openai_api_key"

Alternatively, configure the corresponding environment variables.

5. Run the application

streamlit run streamlit_app.py

Open the local Streamlit URL displayed in your terminal.

Streamlit Community Cloud Deployment

1. Upload the project files to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Set the main file path to "streamlit_app.py".
5. Configure your API keys under Streamlit Secrets.
6. Deploy the application.

The "packages.txt" file installs the system-level Tesseract dependencies.

Requirements

- Python 3.10 or newer recommended.
- Internet connection for AI API requests.
- A valid Groq or OpenAI API key.
- Tesseract OCR for scanned-document processing.

Important Notes

- AI extraction results may contain errors and should be reviewed.
- Financial validation is a basic arithmetic check, not an accounting audit.
- Different currencies should not be combined without conversion.
- OCR accuracy depends on document quality and language support.
- Invoice text is transmitted to the selected AI provider.
- API usage may incur charges depending on the provider and account.

License

This software is distributed under the proprietary license included in "LICENSE.txt".

Purchasers should review the license terms before using or redistributing the application.

Support

For installation problems, bugs, or product-related questions, contact the seller through the support channel provided with your purchase.

---

AI Invoice Extractor Pro
Version 1.0.0