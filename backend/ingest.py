import pandas as pd
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv()

def load_and_ingest():
    print("📦 Dataset load ho raha hai...")
    df = pd.read_csv("flipkart_com-ecommerce_sample.csv")
    
    # Sirf useful columns lo
    df = df[['product_name', 'description', 'retail_price', 'product_category_tree']].dropna()
    df = df.head(500)  # Pehle 500 products
    
    print(f"✅ {len(df)} products mile!")
    
    # Documents banao
    documents = []
    for _, row in df.iterrows():
        content = f"""
        Product: {row['product_name']}
        Category: {row['product_category_tree']}
        Price: {row['retail_price']}
        Description: {row['description'][:300]}
        """
        documents.append(Document(page_content=content))
    
    print("🔄 Embeddings ban rahi hain... (thoda time lagega)")
    
    # Embeddings — free HuggingFace model
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    
    # ChromaDB mein store karo
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    
    print("✅ ChromaDB mein sab store ho gaya!")
    print(f"📊 Total documents: {vectorstore._collection.count()}")

if __name__ == "__main__":
    load_and_ingest()