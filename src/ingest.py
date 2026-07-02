import os
import fitz  # pymupdf
import chromadb
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

# setup
PDF_FOLDER = "data"
CHROMA_FOLDER = "embeddings"

# load embedding model (free, runs locally)
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# setup chromadb
client = chromadb.PersistentClient(path=CHROMA_FOLDER)
collection = client.get_or_create_collection("parkinsons")

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)
    return chunks

def ingest_pdfs():
    pdf_files = [f for f in os.listdir(PDF_FOLDER) if f.endswith(".pdf")]
    print(f"Found {len(pdf_files)} PDFs")
    
    all_chunks = []
    all_ids = []
    all_metadata = []
    
    for pdf_file in pdf_files:
        print(f"Processing {pdf_file}...")
        path = os.path.join(PDF_FOLDER, pdf_file)
        text = extract_text_from_pdf(path)
        chunks = chunk_text(text)
        
        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_ids.append(f"{pdf_file}_{i}")
            all_metadata.append({"source": pdf_file})
    
    print(f"Total chunks: {len(all_chunks)}")
    print("Generating embeddings...")
    
    embeddings = model.encode(all_chunks).tolist()
    
    collection.add(
        documents=all_chunks,
        embeddings=embeddings,
        ids=all_ids,
        metadatas=all_metadata
    )
    
    print("✅ All PDFs ingested into ChromaDB!")

if __name__ == "__main__":
    ingest_pdfs()