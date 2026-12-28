import os
import fitz
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("FilingLens")
st.write("Upload a financial PDF to begin.")

uploaded = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded:
    st.success("Uploaded")
    doc = fitz.open(stream=uploaded.read(), filetype="pdf")
    st.write("Pages:", len(doc))

    for number, page in enumerate(doc, start=1):
        st.text_area(f"Page {number}", page.get_text(), key=number)

    if st.button("Extract key figures"):
        text = ""
        for number, page in enumerate(doc, start=1):
            text += f"[PAGE {number}]\n{page.get_text()}\n"
        text = text[:60000]
        prompt = (
            "Find revenue and net profit in this financial document. "
            "Reply with the value, currency, period and the page number for each. "
            "If a figure is not in the text, say NOT FOUND. Do not guess.\n\n" + text
        )
        result = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
        st.write(result.text)