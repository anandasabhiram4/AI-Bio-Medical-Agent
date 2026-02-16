# main.py
import streamlit as st
from pdf_utils import extract_text_from_pdf
from gemini_utils import ask_gemini
from pubmed_utils import search_pubmed, fetch_abstracts

st.set_page_config(page_title="BioMed Research Copilot", layout="wide")
st.title("🧠 BioMed Research Copilot (Gemini Powered)")

# Upload PDF
uploaded_file = st.file_uploader("Upload a research PDF", type="pdf")
if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())
    text = extract_text_from_pdf("temp.pdf")
    st.success("PDF Extracted Successfully!")

    if st.button("Generate Summary"):
        summary_prompt = f"Summarize this biomedical text in simple terms:\n\n{text[:5000]}"
        summary = ask_gemini(summary_prompt)
        st.subheader("📝 Summary")
        st.write(summary)

    if st.button("Generate Flashcards"):
        flash_prompt = f"Generate flashcards from this biomedical text:\n\n{text[:5000]}"
        flashcards = ask_gemini(flash_prompt)
        st.subheader("🧾 Flashcards")
        st.markdown(flashcards)

    if st.button("Generate MCQs"):
        mcq_prompt = f"Generate 5 multiple choice questions with 4 options and the correct answer from:\n\n{text[:5000]}"
        mcqs = ask_gemini(mcq_prompt)
        st.subheader("🧪 MCQs")
        st.markdown(mcqs)

# PubMed Search
st.header("🔍 Search PubMed")
query = st.text_input("Enter a biomedical topic")
if st.button("Search PubMed"):
    ids = search_pubmed(query)
    if ids:
        abstracts = fetch_abstracts(ids)
        st.text_area("📄 PubMed Abstracts", abstracts, height=300)
        if st.button("Summarize Abstracts"):
            abs_summary = ask_gemini(f"Summarize these PubMed abstracts:\n\n{abstracts}")
            st.markdown(abs_summary)
    else:
        st.warning("No articles found.")
