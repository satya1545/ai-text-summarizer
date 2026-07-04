import streamlit as st
from services.gemini_service import generate_summary

st.set_page_config(page_title="AI Text Summarizer")

st.title(" AI Text Summarizer")

text = st.text_area("Enter your text here:", height=250)

if st.button("Summarize"):
    if text.strip():
        with st.spinner("Generating summary..."):
            summary = generate_summary(text)
        st.subheader("Summary")
        st.write(summary)
    else:
        st.warning("Please enter some text.")