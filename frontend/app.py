import uuid
import os
from pathlib import Path

import streamlit as st

from api import api

# ----------------------------
# Configuration
# ----------------------------

# Use environment variable or default to relative path
BACKEND_DATA_DIR = Path(os.getenv("BACKEND_DATA_DIR", "../backend/data"))
UPLOAD_DIR = BACKEND_DATA_DIR / "uploads"
FAISS_DIR = BACKEND_DATA_DIR / "faiss"

st.set_page_config(
    page_title="ResearchGPT",
    page_icon="📚",
    layout="wide",
)

st.title("📚 ResearchGPT")

# ----------------------------
# Session State
# ----------------------------

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_file" not in st.session_state:
    st.session_state.uploaded_file = None

# ----------------------------
# Sidebar
# ----------------------------

with st.sidebar:

    st.header("📂 Documents")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
    )

    if uploaded_file:

        if st.button("Upload"):

            with st.spinner("Indexing document..."):
                try:
                    result = api.upload_pdf(uploaded_file)
                    st.success(result["message"])
                    st.session_state.uploaded_file = None
                    st.rerun()
                except Exception as e:
                    st.error(f"Upload failed: {str(e)}")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.session_state.thread_id = str(uuid.uuid4())

        st.rerun()

    st.sidebar.subheader("📄 Uploaded Documents")

    if UPLOAD_DIR.exists():
        pdfs = list(UPLOAD_DIR.glob("*.pdf"))
        if pdfs:
            for pdf in pdfs:
                st.sidebar.write(f"📄 {pdf.name}")
        else:
            st.sidebar.write("No documents uploaded yet")
    else:
        st.sidebar.write("No documents uploaded yet")

# ----------------------------
# Check if any documents are uploaded
# ----------------------------

faiss_index_exists = (FAISS_DIR / "index.faiss").exists()

if not faiss_index_exists:
    st.info("📄 💡 Tip: Upload a PDF document from the sidebar for better answers with sources!")

# ----------------------------
# Chat History
# ----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            if "sources" in message:

                with st.expander("📚 Sources"):

                    for source in message["sources"]:

                        st.write(
                            f"📄 {source['source']} (Page {source['page']})"
                        )

# ----------------------------
# Chat Input
# ----------------------------

question = st.chat_input(
    "Ask anything..." if not faiss_index_exists else "Ask your document..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            try:
                response = api.chat(
                    st.session_state.thread_id,
                    question,
                )

                st.markdown(response["answer"])

                if response["sources"]:
                    with st.expander("📚 Sources"):

                        for source in response["sources"]:

                            st.write(
                                f"📄 {source['source']} (Page {source['page']})"
                            )
            except Exception as e:
                st.error(f"Chat failed: {str(e)}")
                response = None

    if response:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response["answer"],
                "sources": response["sources"],
            }
        )