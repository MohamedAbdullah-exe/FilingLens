import os
import re
import json
import fitz
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def numbers_in(text):
    return [n.replace(",", "") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text)]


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
            "Return only a JSON list. Each item needs: name, value (the number "
            "exactly as written), unit, period, page. "
            "If a figure is not in the text, set value to NOT FOUND. Do not guess.\n\n" + text
        )
        try:
            result = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt,
                config={"response_mime_type": "application/json"},
            )
            for item in json.loads(result.text):
                st.subheader(item["name"])
                st.write(item["value"], item.get("unit"), item.get("period"), "Page:", item.get("page"))
                wanted = numbers_in(str(item["value"]))
                page_no = str(item.get("page"))
                found = (
                    bool(wanted)
                    and page_no.isdigit()
                    and 1 <= int(page_no) <= len(doc)
                    and wanted[0] in numbers_in(doc[int(page_no) - 1].get_text())
                )
                if found:
                    st.success("Number found on that page")
                else:
                    st.warning("Check manually")
        except Exception as error:
            st.error(f"Something went wrong, please try again. Details: {error}")
