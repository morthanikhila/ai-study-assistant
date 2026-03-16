from dotenv import load_dotenv
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# load environment variables
load_dotenv()

# Load PDF
loader = PyPDFLoader("notes.pdf")
documents = loader.load()

# Split text
text_splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

docs = text_splitter.split_documents(documents)

# HuggingFace embeddings (FREE)
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# Create vector database
db = FAISS.from_documents(docs, embeddings)

# Ask questions
while True:
    query = input("\nAsk a question about the PDF (type 'exit' to quit): ")

    if query.lower() == "exit":
        break

    docs = db.similarity_search(query)

    print("\nAnswer from document:\n")
    print(docs[0].page_content)