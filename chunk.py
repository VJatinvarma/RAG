from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def chunk_documents(docs: list[Document])->list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=512,chunk_overlap=50,
                                separators=["\n\n", "\n", ". ", "! ", "? ", " ", ""],)
    chunks = splitter.split_documents(docs)
    return chunks