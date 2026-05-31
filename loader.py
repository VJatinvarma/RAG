from langchain_community.document_loaders import PyMuPDFLoader

def load(uploadedFile):
    if uploadedFile.endswith(".pdf"):
        loader=PyMuPDFLoader(uploadedFile)
    else:
        raise ValueError(f"Unsupported File type {uploadedFile}")
    
    return loader.load()
