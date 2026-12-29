from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from app.rag.text_splitter import chunks

embeddings = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

#2 Create Vector store

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db",
    collection_name="rohit_protfolio"
)
# 3. Print Output
print("Total Chunks Stored:", vector_store._collection.count())
print("Vector Store Created Successfully!")