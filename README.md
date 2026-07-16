# 🚀 High-Speed Hybrid RAG System

> ⚡ Blazing-fast Retrieval-Augmented Generation (RAG) system built for speed, privacy, and scalability.

---

## 🌟 Overview

This project is a **high-performance RAG pipeline** designed to process PDF documents and deliver **near real-time, context-aware answers**. It combines **local embedding models** with **ultra-fast cloud inference** to achieve sub-second latency.

### ✅ Key Benefits
- 🔒 Data Privacy (local embeddings)
- ⚡ Ultra-low latency responses (~400–600ms)
- 💸 Reduced API costs
- 📈 Scalable backend architecture

---

## 🛠️ Tech Stack

- 🧠 **LLM (Generation):** Groq (Llama-3.1-8b-instant) — LPU-powered ultra-fast inference  
- 🔎 **Embeddings:** HuggingFace (BAAI/bge-small-en-v1.5) — locally hosted  
- 📦 **Vector Store:** FAISS — efficient similarity search  
- ⚙️ **Backend:** FastAPI — async APIs with Swagger docs  
- 🔐 **Security:** SlowAPI — rate limiting (5 req/min)

---

## 🏗️ Architecture

PDF Upload → Chunking → Local Embeddings → FAISS Index → Retrieval → Groq LLM → Response

### 🔄 Pipeline Breakdown

- 📄 **Document Ingestion:** Upload PDFs via API  
- ✂️ **Chunking:** Context-aware splitting using SentenceSplitter  
- 🔢 **Indexing:** Local embeddings stored in FAISS  
- 🔍 **Retrieval:** Fetch relevant chunks  
- 🧠 **Generation:** Groq synthesizes final answer  

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository
git clone https://github.com/VishwajeetJa/RAG-System-Internship.git  
cd RAG-System-Internship  

### 2️⃣ Install Dependencies
pip install -r requirements.txt  

### 3️⃣ Configure Environment
cp .env.example .env  

Add your API key:  
GROQ_API_KEY=your_api_key_here  

### 4️⃣ Run the Application
python main.py  

---

## 🧪 API Testing

Open Swagger UI:  
http://127.0.0.1:8000/docs  

### Endpoints:
- POST /upload → Upload PDF  
- POST /ask → Query document  

---

## 📈 Performance

- ⚡ **Latency:** ~400–600 ms  
- 🔁 **Rate Limit:** 5 requests/min  
- 📊 **Optimized for real-time querying**

---

## 💡 Highlights

✔️ Hybrid architecture (Local + Cloud)  
✔️ Fast and scalable  
✔️ Cost-efficient  
✔️ Developer-friendly  

---

## 🔮 Future Improvements

- 🔄 Streaming responses  
- 🌐 Multi-document querying  
- 📊 Dashboard UI  
- ☁️ Cloud deployment (AWS/GCP)  

---

## 🤝 Contributing

Feel free to fork the repo and submit PRs 🚀

---

## 📬 Contact

**Vishwajeet Jadhav**  
Open for opportunities and collaborations  

---

⭐ If you found this useful, don’t forget to star the repo!
