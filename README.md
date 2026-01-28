🚀 High-Speed Hybrid RAG System
This project is a high-performance Retrieval-Augmented Generation (RAG) system built with FastAPI. It is designed to process PDF documents and provide near-instant answers by leveraging a hybrid architecture of local embedding models and cloud-based LPU inference.

🛠️ Technical Stack
To optimize for both speed and privacy, I chose the following stack:

LLM (Generation): Groq (Llama-3.1-8b-instant) — Utilizes LPU (Language Processing Unit) technology for sub-500ms response times.

Embeddings (Vectorization): HuggingFace (BAAI/bge-small-en-v1.5) — Locally hosted for data privacy and to reduce API cost.

Vector Store: FAISS (Facebook AI Similarity Search) — A high-performance library for efficient similarity search in 384-dimensional space.

API Framework: FastAPI — Chosen for its asynchronous capabilities and automatic Swagger UI documentation.

Security: SlowAPI — Implemented rate-limiting to protect endpoints from abuse.

🏗️ System Architecture
The system follows a standard RAG pipeline but is optimized for the "Developer Tier":

Document Ingestion: PDF files are uploaded via a multipart/form-data endpoint.

Chunking: Documents are split using SentenceSplitter to maintain context.

Indexing: Text is converted to vectors locally and stored in a FlatL2 FAISS index.

Retrieval & Generation: Relevant context is retrieved and sent to Groq's cloud API for final answer synthesis.

🚀 Setup & Installation
Clone the Repository:

Bash
git clone https://github.com/VishwajeetJa/RAG-System-Internship.git
cd RAG-System-Internship
Install Dependencies:

Bash
pip install -r requirements.txt
Environment Configuration:

Create a .env file from the .env.example template.

Add your GROQ_API_KEY.

Run the Application:

Bash
python main.py
🧪 Testing the API
Once the server is running, you can access the interactive lab at: http://127.0.0.1:8000/docs

Use the /upload endpoint to send your PDF.

Use the /ask endpoint to query the document.

📈 Performance Highlights
Average Latency: ~400ms - 600ms.

Scalability: Rate-limited at 5 requests/minute to ensure stability.