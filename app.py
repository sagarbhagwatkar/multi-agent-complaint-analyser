import streamlit as st
import os
from typing import Dict, Any
from pipeline import process_complaints
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Telecom Complaint Analyzer", layout="wide")
st.title("📊 Telecom Complaint Analyzer")

st.markdown("""
This app lets you ask questions about telecom complaints and generates answers using a multi-agent pipeline.
""")

# Sidebar: User input
st.sidebar.header("Ask a Question")
question = st.sidebar.text_area("Your Question", value="e.g. plot a pie chart for number of complaints based on months?")
run_btn = st.sidebar.button("Run Analysis")

# Use OpenAI key from .env
openai_api_key = os.getenv("OPENAI_API_KEY", "")
data_dir = "data/complaints"

if run_btn and question.strip():
    with st.spinner("Running pipeline..."):
        result = process_complaints(data_dir, question, openai_api_key)

    # Only show answer
    st.subheader("Answer")
    answer = result.get("answer", "No answer generated.")
    st.write(answer)
    #st.code(answer, language="markdown")
  
else:
    st.info("Enter a question and click 'Run Analysis' to start.")
