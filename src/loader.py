from llama_index.core import SimpleDirectoryReader
from langchain_core.documents import Document


def load_pdf(pdf_path):

    llama_docs = SimpleDirectoryReader(
        input_files=[pdf_path]
    ).load_data()

    # Convert LlamaIndex docs → LangChain docs
    documents = []

    for doc in llama_docs:
        documents.append(
            Document(
                page_content=doc.text,
                metadata=doc.metadata
            )
        )

    return documents