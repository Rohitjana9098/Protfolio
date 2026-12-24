from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from app.rag.document_loader import docs

# 1. Character Text Splitter
text_spliter = RecursiveCharacterTextSplitter (
    chunk_size = 500,
    chunk_overlap = 50,
    length_function = len
)

#Split the docs
chunks = text_spliter.split_documents(docs)

print("Recursive Character Text Splitter")
print("Total chunks:", len(chunks))

if chunks:
    print("First chunk content:", chunks[0].page_content)