import streamlit as st

from src.loader import load_pdf
from src.chunking import chunk_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.retrieval import get_retriever
from src.llm_chain import build_qa_chain
from src.summarizer import summarize_section
from src.evaluation import measure_latency
from utils.helpers import save_uploaded_file

st.title("Research Paper AI Assistant")

uploaded_file = st.file_uploader("Upload Research Paper", type="pdf")

if uploaded_file:

    pdf_path = save_uploaded_file(uploaded_file)

    documents = load_pdf(pdf_path)

    chunks = chunk_documents(documents)

    embeddings = get_embedding_model()

    vector_db = create_vector_store(chunks, embeddings)

    retriever = get_retriever(vector_db)

    qa_chain = build_qa_chain(retriever)

    st.success("Paper indexed successfully")

    query = st.text_input("Ask a question about the paper")

    if st.button("Submit"):

        answer, latency = measure_latency(qa_chain, query)

        st.write("### Answer")
        st.write(answer)

        st.write("Latency:", latency)

    st.write("### Section Summaries")

    if st.button("Summarize Methodology"):

        summary = summarize_section(qa_chain, "methodology")

        st.write(summary)

    if st.button("Summarize Results"):

        summary = summarize_section(qa_chain, "results")

        st.write(summary)

    if st.button("Summarize Conclusion"):

        summary = summarize_section(qa_chain, "conclusion")

        st.write(summary)