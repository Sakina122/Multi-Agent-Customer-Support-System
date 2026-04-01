# rag/retriever.py
# rag/retriever.py

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def load_retriever():
    # Load PDF
    loader = PyPDFLoader("rag/clothing_ecommerce_policy.pdf")
    docs = loader.load()

    # Split into chunks
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = splitter.split_documents(docs)

    # Generate embeddings
    embeddings = HuggingFaceEmbeddings()

    # Create vectorstore
    vectorstore = FAISS.from_documents(split_docs, embeddings)

    # Convert to retriever
    retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 3})

    return retriever