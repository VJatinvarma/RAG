from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os

def generate_ans(userquery,chunks):
    context="\n\n".join([doc.page_content for doc in chunks])
    prompt_template=PromptTemplate(
        input_variables=["context","question"],
        template="""
        Use the following context to answer the question.
        If the answer is not in the context, say "I don't know".
        
        Context: {context}
        
        Question: {question}
        
        Answer:"""
    )

    llm=ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL"),
        temperature=0.1,
        api_key=os.getenv("GEMINI_API_KEY"),
    )

    chain=prompt_template|llm
    response=chain.invoke({
        "context": context,
        "question": userquery,
    })

    return response.content

