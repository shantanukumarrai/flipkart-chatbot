from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def get_rag_chain():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    
    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model_name=os.getenv("GROQ_MODEL", "llama3-8b-8192")
    )
    
    prompt = ChatPromptTemplate.from_template("""
    You are a Flipkart product recommendation assistant.
    Based on the products below, answer the user's query helpfully.
    
    Available Products:
    {context}
    
    User Query: {question}
    
    Give a helpful response mentioning product names, prices and features.
    """)
    
    def rag_chain(question: str) -> str:
        docs = retriever.invoke(question)
        context = "\n\n".join([doc.page_content for doc in docs])
        chain = prompt | llm | StrOutputParser()
        result = chain.invoke({"context": context, "question": question})
        print("RESPONSE TYPE:", type(result))
        print("RESPONSE:", result[:100])
        return str(result)
    
    return rag_chain