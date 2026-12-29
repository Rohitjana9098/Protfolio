
from langchain_chroma import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings
from app.rag.text_splitter import chunks

# 1. Initialize lightweight embeddings
embeddings = FastEmbedEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    threads=1,
    batch_size=8
)

# 2. Create Vector Store
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db",
    collection_name="rohit_protfolio"
)

# 3. Print Output
print("Total Chunks Stored:", vector_store._collection.count())
print("Vector Store Created Successfully!")
