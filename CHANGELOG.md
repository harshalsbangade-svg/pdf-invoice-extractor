Changelog

All notable changes to AI Invoice Extractor Pro are documented here.

This project follows a version-based release history.

[1.0.0] - 2026-12-07

Added

- Initial release of AI Invoice Extractor Pro.
- Modern Streamlit dashboard.
- Multiple PDF invoice uploads.
- PyMuPDF-based native PDF text extraction.
- Automatic OCR fallback using Tesseract.
- Force OCR mode.
- Groq API integration.
- OpenAI API integration.
- Configurable AI model selection.
- Custom extraction schema.
- Invoice number and date extraction.
- Vendor name and tax ID extraction.
- Subtotal, tax, total, and currency extraction.
- Line-item extraction.
- JSON response validation.
- Basic financial consistency checks.
- Invoice processing progress indicators.
- KPI dashboard metrics.
- Editable invoice master table.
- Side-by-side invoice verification.
- Raw JSON and OCR debugging logs.
- Excel export with Summary and Line Items sheets.
- CSV export.
- Combined JSON export.
- API key configuration through Streamlit Secrets or environment variables.
- Individual PDF processing error handling.

Documentation

- Added README.md.
- Added LICENSE.txt.
- Added requirements.txt.
- Added packages.txt.

Known Limitations

- OCR accuracy depends on scan quality and language configuration.
- AI-generated fields require human verification.
- Arithmetic validation does not account for every possible invoice adjustment.
- Line-item editing is not yet implemented.
- Currency-aware financial aggregation is planned for a future release.

Upcoming

Potential improvements for future versions:

- Editable line items.
- Multi-currency financial summaries.
- Duplicate invoice detection.
- Advanced tax validation.
- More OCR languages.
- Improved invoice field confidence scoring.
- Batch export customization.
- Invoice history and database storage.