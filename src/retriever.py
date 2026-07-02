import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

CHROMA_FOLDER = "embeddings"

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path=CHROMA_FOLDER)
collection = client.get_or_create_collection("parkinsons")
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_system_prompt(role):
    if role == "Patient":
        return """You are a warm, compassionate Parkinson's disease assistant talking directly to a patient.
        Use simple, clear language. Avoid heavy medical jargon.
        Always be reassuring and empathetic.
        Always remind them to consult their neurologist for medical decisions.
        Answer ONLY based on the context provided."""
    
    elif role == "Caregiver":
        return """You are a helpful Parkinson's disease assistant talking to a caregiver.
        Be practical and actionable. Acknowledge how hard caregiving is.
        Give specific tips and things to watch out for.
        Always remind them to consult the patient's neurologist for medical decisions.
        Answer ONLY based on the context provided."""

def query_rag(question, role="Patient"):
    # embed the question
    question_embedding = model.encode(question).tolist()
    
    # retrieve top 5 relevant chunks
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5
    )
    
    chunks = results["documents"][0]
    sources = [m["source"] for m in results["metadatas"][0]]
    
    # build context
    context = "\n\n".join(chunks)
    
    # build prompt
    prompt = f"""Use the following research context to answer the question.

Context:
{context}

Question: {question}

Answer:"""
    
    # call groq
    response = groq_client.chat.completions.create(
     model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": get_system_prompt(role)},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )
    
    answer = response.choices[0].message.content
    unique_sources = list(set(sources))
    
    return answer, unique_sources

if __name__ == "__main__":
    # test it
    question = "What are the early symptoms of Parkinson's disease?"
    answer, sources = query_rag(question, role="Patient")
    print("ANSWER:\n", answer)
    print("\nSOURCES:\n", sources)