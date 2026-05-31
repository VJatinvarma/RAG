from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_pinecone import PineconeVectorStore
from dotenv import load_dotenv
from pinecone import Pinecone
import os

load_dotenv()

def get_embedding_model():
    embeddings = HuggingFaceBgeEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    return embeddings

def build_vector_store(chunks):
    model=get_embedding_model()
    vectorstore=PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=model,
        index_name=os.getenv("INDEX_NAME"),
    )
    return vectorstore

def load_vectorstore():
    model=get_embedding_model()
    vectorstore=PineconeVectorStore(
        index_name=os.getenv("INDEX_NAME"),
        embedding=model,
    )
    return vectorstore
