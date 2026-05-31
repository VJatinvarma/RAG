from src.loader import load
from src.chunk import chunk_documents
from src.embedder import build_vector_store
from src.retrival import retriever
from src.generator import generate_ans
import os

def ingest(file_path):
    docs=load(file_path)

    chunks=chunk_documents(docs)

    vectorstore=build_vector_store(chunks)

    return vectorstore

def query(userquery,vectorstore):
    chunks=retriever(userquery,vectorstore)

    response=generate_ans(userquery,chunks)

    return response

def clear_index():
    from pinecone import Pinecone
    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    index = pc.Index(os.getenv("INDEX_NAME"))
    index.delete(delete_all=True)
    print("Index cleared")