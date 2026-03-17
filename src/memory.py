from langchain_core.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

sample_docs = [
    Document(page_content="Microsoft's internal strategy document states a target price of $350 for MSFT stock.", metadata={"source": "internal_docs/strategy.txt"}),
    Document(page_content="Microsoft's internal research report indicates strong growth in their cloud division.", metadata={"source": "internal_docs/research.txt"}),
    Document(page_content="Microsoft's internal financial report shows a current price of $300 for MS   FT stock.", metadata={"source": "internal_docs/financial.txt"}),
]    

vectorstore = FAISS.from_documents(sample_docs, embeddings)

@tool
def retrieve_internal_docs(query: str) -> str:
    """
    Useful for searching internal company documents, manuals, and secure knowledge bases.
    Use this when the user asks about private company info or 'secret' codes.
    """

    docs = vectorstore.similarity_search(query, k=1)
    return docs[0].page_content if docs else "No relevant internal documents found."    
