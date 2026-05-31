import streamlit as st
import os
from src.pipeline import ingest, query, clear_index

st.title("Chat with your PDF")
st.set_page_config(
    page_title="RAG",
)

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    if "vectorstore" not in st.session_state or st.session_state.get("current_file") != uploaded_file.name:
        with st.spinner("Indexing your PDF..."):
            
            
            clear_index()
            
            
            if "vectorstore" in st.session_state:
                del st.session_state.vectorstore

            
            temp_path = f"temp_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.read())
            
            
            st.session_state.vectorstore = ingest(temp_path)
            
            
            st.session_state.current_file = uploaded_file.name
            

            os.remove(temp_path)
            
        st.success("PDF indexed! You can now ask questions.")


if "vectorstore" in st.session_state:
    userquery = st.text_input("Ask a question about your PDF")
    if userquery:
        with st.spinner("Thinking..."):
            answer = query(userquery, st.session_state.vectorstore)
        st.write(answer)
else:
    st.info("Please upload a PDF to get started")
