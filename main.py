import os
import time
import faiss
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException, Request
from pydantic import BaseModel
from dotenv import load_dotenv

from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.vector_stores.faiss import FaissVectorStore

load_dotenv()

# Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
Settings.llm = Groq(model="llama-3.1-8b-instant", api_key=GROQ_API_KEY)
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

app = FastAPI(title="Vishwajeet's RAG System")
index = None

class QueryRequest(BaseModel):
    question: str

@app.post("/upload")
async def upload_file(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    os.makedirs("data", exist_ok=True)
    file_path = os.path.join("data", file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    background_tasks.add_task(process_docs)
    return {"message": "File received. Processing..."}

def process_docs():
    global index
    try:
        documents = SimpleDirectoryReader("./data").load_data()
        faiss_index = faiss.IndexFlatL2(384) # 384 for bge-small
        vector_store = FaissVectorStore(faiss_index=faiss_index)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        index = VectorStoreIndex.from_documents(documents, storage_context=storage_context)
        print("SUCCESS: System Ready.")
    except Exception as e:
        print(f"Error: {e}")

@app.post("/ask")
async def ask_question(query: QueryRequest):
    global index
    if index is None: raise HTTPException(status_code=400, detail="Upload first")
    start = time.time()
    response = index.as_query_engine().query(query.question)
    return {"answer": str(response), "latency_ms": round((time.time() - start) * 1000, 2)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)