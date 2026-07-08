import os
from google.adk.agents import Agent
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb
from docx import Document
from pypdf import PdfReader

# 1. Initialize a lightweight local Vector DB
chroma_client = chromadb.PersistentClient(path="./chroma_db")
# Using Chroma's default lightweight embedding function
collection = chroma_client.get_or_create_collection(name="knowledge_base")

# 2. Define the tool the Agent will use to search your documents
def search_knowledge_base(query: str) -> str:
    """
    Searches the local knowledge base for documents matching the user's query.
    Use this tool whenever the user asks about private notes, internal docs, or uploaded files.
    """
    results = collection.query(
        query_texts=[query],
        n_results=3 # Retrieve top 3 most relevant snippets
    )
    
    # Flatten the results into a readable string for the LLM
    documents = results.get("documents", [[]])[0]
    if not documents:
        return "No relevant internal documents found."
        
    return "\n---\n".join(documents)

# 3. Define helper functions to extract text from different document types
def extract_text_from_txt(filepath: str) -> str:
    """Extract text from .txt file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def extract_text_from_docx(filepath: str) -> str:
    """Extract text from .docx file."""
    doc = Document(filepath)
    return "\n".join([paragraph.text for paragraph in doc.paragraphs])

def extract_text_from_pdf(filepath: str) -> str:
    """Extract text from .pdf file."""
    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_md(filepath: str) -> str:
    """Extract text from .md file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def extract_text(filepath: str) -> str:
    """Extract text from various document types."""
    _, ext = os.path.splitext(filepath)
    ext = ext.lower()
    
    try:
        if ext == ".txt":
            return extract_text_from_txt(filepath)
        elif ext == ".docx":
            return extract_text_from_docx(filepath)
        elif ext == ".pdf":
            return extract_text_from_pdf(filepath)
        elif ext == ".md":
            return extract_text_from_md(filepath)
        else:
            return ""
    except Exception as e:
        print(f"Error extracting text from {filepath}: {e}")
        return ""

# 4. Define a helper function to index new documents
def index_local_documents():
    """Reads files from source_docs folder, chunks them, and saves them to ChromaDB."""
    docs_dir = "./source_docs"
    if not os.path.exists(docs_dir):
        os.makedirs(docs_dir)
        return

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    supported_extensions = {".txt", ".docx", ".pdf", ".md"}
    
    for filename in os.listdir(docs_dir):
        _, ext = os.path.splitext(filename)
        if ext.lower() in supported_extensions:
            filepath = os.path.join(docs_dir, filename)
            content = extract_text(filepath)
            
            if content.strip():
                # Split text into smaller chunks
                chunks = text_splitter.split_text(content)
                
                # Add to vector database
                ids = [f"{filename}_{i}" for i in range(len(chunks))]
                collection.upsert(documents=chunks, ids=ids)
                print(f"Indexed {filename}: {len(chunks)} chunks")

# Index files on startup
index_local_documents()

# 5. Define the ADK Agent
root_agent = Agent(
    name="local_rag_agent",
    model="gemini-2.5-flash",
    description="An intelligent agent capable of answering questions based on your private local documents.",
    tools=[search_knowledge_base], # Attaching our semantic search tool
    instruction="""
    You are a Private Knowledge Assistant. Your goal is to answer questions using the custom knowledge base provided.
    
    Guidelines:
    1. Always use the `search_knowledge_base` tool if the user asks questions about their notes, projects, documents, or custom data.
    2. Rely on the retrieved snippets to formulate your answer.
    3. If the tool returns data that doesn't answer the question, state clearly that the information isn't available in your knowledge base.
    4. Keep your tone professional, analytical, and objective.
    """
)