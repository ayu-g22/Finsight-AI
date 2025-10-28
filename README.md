#  FinSight AI — Intelligent Financial Assistant for Excel

**FinSight AI** is an AI-powered financial assistant that integrates directly with **Microsoft Excel** through an Office Add-in.  
It reads spreadsheet data, stores financial insights in a **local vector database (ChromaDB)**, and uses a **Retrieval-Augmented Generation (RAG)** pipeline powered by **Ollama (Phi-3 model)** to answer contextual questions about your data — all locally and privately.

---

##  Features

- Excel Add-in powered by **Office JS API**  
- Context-aware financial insights via **RAG pipeline**  
- Fully **local setup** — no cloud dependency  
- **Vector search** with ChromaDB  
- Built using **FastAPI + React + TypeScript + Python**  
- Free and privacy-focused — works offline using **Ollama**  

---

##  Tech Stack

| Layer | Technologies |
|-------|---------------|
| **Frontend (Excel Add-in)** | React, TypeScript, Office JS, Shadcn/UI |
| **Backend** | FastAPI, Python, LangChain, Ollama |
| **Vector DB** | ChromaDB |
| **Embeddings** | SentenceTransformers (`all-MiniLM-L6-v2`) |
| **UI Libraries** | TanStack Query, Shadcn/UI |
| **Deployment (optional)** | Vercel / Render / Localhost |

---

##  Installation & Setup

### 1️ Clone the repository
```bash
git clone https://github.com/<your-username>/finsight-ai.git
cd finsight-ai
```


### 2 Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# or source venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
uvicorn app:app --reload
```

Backend will run at: http://127.0.0.1:8000

### 3️⃣ Frontend Setup
```bash
cd frontend/finsight-frontend
npm install
npm run dev
```


✅ Frontend runs at: http://localhost:5173/

### 4️⃣ Ollama Setup

Install Ollama from https://ollama.ai/download

Then run:
```bash
ollama pull phi3
```

to download the Phi-3 model.

### 5️⃣ Excel Add-in Setup

Open Excel → Developer Tab → Add-ins → Upload My Add-in

```bash
Browse to:
frontend/public/manifest.xml

Open task pane → test with buttons:

Read Excel Range

Add to AI Memory

Ask
```

