# FilingLens

A Streamlit app that reads a financial PDF and uses the Gemini API to find revenue and net profit, with page numbers. Built with AI coding assistance (Claude).

The app checks that each extracted number appears on the page Gemini cites, and flags it for manual checking if not.

## Run it
1. pip install streamlit pymupdf python-dotenv google-genai
2. Create a .env file containing GEMINI_API_KEY=your_key
3. streamlit run app.py

## Limitations
- The check confirms a number is on the page, not that it is the right figure.
- Only the first 60,000 characters are sent to Gemini.
- Scanned PDFs are not supported.
