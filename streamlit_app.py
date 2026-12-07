
import streamlit as st
import pdfplumber
import pandas as pd
import re
import io

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="PDF Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }

    .title {
        font-size: 34px;
        font-weight: 700;
        color: #172554;
    }

    .subtitle {
        color: #64748b;
        font-size: 15px;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------
# INVOICE EXTRACTION FUNCTION
# -----------------------------
def extract_invoice_data(pdf_file):

    text = ""

    try:
        pdf_file.seek(0)

        with pdfplumber.open(pdf_file) as pdf:

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        if not text.strip():
            raise ValueError(
                "PDF contains no extractable text."
            )

    except Exception as e:
        raise ValueError(f"Unable to read PDF: {e}")

    # Normalize text
    text = re.sub(r'[ \t]+', ' ', text)

    # -------------------------
    # INVOICE NUMBER
    # -------------------------
    invoice_patterns = [
        r'Invoice\s*(?:Number|No\.?|#)\s*[:\-]?\s*([A-Z0-9][A-Z0-9/-]+)',
        r'Bill\s*(?:Number|No\.?)\s*[:\-]?\s*([A-Z0-9][A-Z0-9/-]+)'
    ]

    invoice_number = None

    for pattern in invoice_patterns:
        match = re.search(
            pattern, text, re.IGNORECASE
        )

        if match:
            invoice_number = match.group(1)
            break

    # -------------------------
    # INVOICE DATE
    # -------------------------
    date_patterns = [
        r'(?:Invoice\s*)?Date\s*[:\-]?\s*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        r'(?:Invoice\s*)?Date\s*[:\-]?\s*(\d{4}-\d{2}-\d{2})',
        r'(?:Invoice\s*)?Date\s*[:\-]?\s*([A-Za-z]+\s+\d{1,2},?\s+\d{4})'
    ]

    invoice_date = None

    for pattern in date_patterns:
        match = re.search(
            pattern, text, re.IGNORECASE
        )

        if match:
            invoice_date = match.group(1)
            break

    # -------------------------
    # VENDOR NAME
    # -------------------------
    vendor_name = None

    vendor_patterns = [
        r'(?:Vendor|Supplier|Seller)\s*Name\s*[:\-]?\s*(.+)',
        r'(?:From|Billed\s+By)\s*[:\-]?\s*(.+)'
    ]

    lines = text.splitlines()

    for pattern in vendor_patterns:
        match = re.search(
            pattern, text, re.IGNORECASE
        )

        if match:
            vendor_name = match.group(1).strip()
            break

    # Fallback: first meaningful line
    if not vendor_name and lines:
        for line in lines:
            line = line.strip()

            if (
                line
                and not re.search(
                    r'invoice|tax invoice|bill to',
                    line,
                    re.IGNORECASE
                )
            ):
                vendor_name = line
                break

    # -------------------------
    # TOTAL AMOUNT
    # -------------------------
    total_patterns = [
        r'(?:Grand\s+Total|Total\s+Amount|Invoice\s+Total|Amount\s+Due|Net\s+Payable|Total)\s*[:\-]?\s*(?:INR|USD|EUR|Rs\.?|₹|\$|€)?\s*([\d,]+\.?\d*)',
    ]

    total_amount = None

    for pattern in total_patterns:
        matches = re.findall(
            pattern, text, re.IGNORECASE
        )

        if matches:
            total_amount = matches[-1]
            break

    # -------------------------
    # RETURN DATA
    # -------------------------
    return {
        "Invoice Number": invoice_number or "Not Found",
        "Date": invoice_date or "Not Found",
        "Vendor Name": vendor_name or "Not Found",
        "Total Amount": (
            float(total_amount.replace(",", ""))
            if total_amount else None
        ),
        "File Name": pdf_file.name
    }


# -----------------------------
# EXCEL EXPORT FUNCTION
# -----------------------------
def create_excel(dataframe):

    output = io.BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        dataframe.to_excel(
            writer,
            index=False,
            sheet_name="Invoices"
        )

        worksheet = writer.sheets["Invoices"]

        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            worksheet.column_dimensions[
                column_cells[0].column_letter
            ].width = min(max_length + 3, 40)

    output.seek(0)

    return output.getvalue()


# -----------------------------
# MAIN UI
# -----------------------------
st.markdown(
    '<div class="title">📄 PDF Invoice Extractor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload multiple PDF invoices, automatically extract important information, and export the results to Excel.</div>',
    unsafe_allow_html=True
)

st.divider()

# Upload PDFs
uploaded_files = st.file_uploader(
    "Upload your PDF invoices",
    type=["pdf"],
    accept_multiple_files=True,
    help="You can upload multiple PDF invoices at once."
)

# Session state
if "invoice_data" not in st.session_state:
    st.session_state.invoice_data = None

if uploaded_files:

    st.info(
        f"{len(uploaded_files)} PDF file(s) selected."
    )

    if st.button(
        "🚀 Extract Invoice Data",
        type="primary",
        use_container_width=True
    ):

        results = []
        errors = []

        progress = st.progress(0)

        for index, pdf_file in enumerate(uploaded_files):

            try:
                invoice = extract_invoice_data(pdf_file)
                results.append(invoice)

            except Exception as error:

                errors.append({
                    "File": pdf_file.name,
                    "Error": str(error)
                })

            progress.progress(
                (index + 1) / len(uploaded_files)
            )

        st.session_state.invoice_data = pd.DataFrame(
            results,
            columns=[
                "Invoice Number",
                "Date",
                "Vendor Name",
                "Total Amount",
                "File Name"
            ]
        )

        st.session_state.invoice_errors = errors

        st.success(
            f"Processing completed! "
            f"{len(results)} invoice(s) processed."
        )

# -----------------------------
# DISPLAY RESULTS
# -----------------------------
if st.session_state.invoice_data is not None:

    df = st.session_state.invoice_data

    st.subheader("📊 Extraction Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Invoices Processed",
        len(df)
    )

    col2.metric(
        "Successful Extractions",
        len(df)
    )

    errors = st.session_state.get(
        "invoice_errors", []
    )

    col3.metric(
        "Skipped Files",
        len(errors)
    )

    if not df.empty:

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # Excel Download
        excel_file = create_excel(df)

        st.download_button(
            label="📥 Download as Excel (.xlsx)",
            data=excel_file,
            file_name="extracted_invoices.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    else:
        st.warning(
            "No invoice data could be extracted."
        )

    # -------------------------
    # ERROR REPORT
    # -------------------------
    if errors:

        st.warning(
            f"{len(errors)} PDF file(s) could not be processed."
        )

        with st.expander("View skipped files and errors"):

            for error in errors:

                st.error(
                    f"**{error['File']}**: {error['Error']}"
                )

    # Reset
    if st.button("🗑️ Clear Results"):

        st.session_state.invoice_data = None
        st.session_state.invoice_errors = []

        st.rerun()

else:

    st.info(
        "Upload PDF invoices to get started."
    )


# -----------------------------
# FOOTER
# -----------------------------
st.divider()

st.caption(
    "PDF Invoice Extractor | Built with Streamlit, "
    "pdfplumber and Pandas"
)
