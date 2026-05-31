
def retriever(userquery,vectorstore):
    userquery="Represent this sentence for searching relevant passages: "+userquery
    results=vectorstore.similarity_search(
        query=userquery,
        k=4,
    )
    return results
