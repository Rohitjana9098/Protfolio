from langchain_community.document_loaders import PyPDFLoader

PDF_PATH = r"D:\Personal Protfolio\ai_backend\data\Rohit_Jana_Resuma.pdf"

loader = PyPDFLoader(PDF_PATH)

docs = loader.load()

#2 print docs info
for doc in docs:
    print(doc.page_content);