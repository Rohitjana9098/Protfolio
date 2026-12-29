
from langchain_chroma import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings

# 1. Initialize lightweight embeddings
embeddings = FastEmbedEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    threads=1,
    batch_size=8
)

# 2. Connect to existing ChromaDB
vector_store = Chroma(
    collection_name="rohit_protfolio",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)

print("Collection Count:", vector_store._collection.count())

# 3. Create retriever
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)

# 4. Retrieve documents
def retrieve_documents(query: str):
    return retriever.invoke(query)


# 5. User input
if __name__ == "__main__":

    query = input("Ask something about Rohit: ")

    results = retrieve_documents(query)

    print("\nRetrieved Documents:", len(results))

    for i, doc in enumerate(results, start=1):
        print(f"\nDocument {i}:")
        print(doc.page_content)
        print("Metadata:", doc.metadata)
