# FilingLens

A Streamlit app that reads a financial PDF and uses the Gemini API to find revenue and net profit, with page numbers. Built with AI coding assistance (Claude).

## Run it
1. pip install streamlit pymupdf python-dotenv google-genai
2. Create a .env file containing GEMINI_API_KEY=your_key
3. streamlit run app.py

## Limitations
- Only the first 60,000 characters are sent to Gemini.
- Scanned PDFs are not supported.
- Figures should be checked against the source page.
