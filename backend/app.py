from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.docstore.document import Document
import os

app = FastAPI()

# Allow CORS (frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Setup embeddings (free) ---
embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# --- Setup local vector store ---
vectordb = Chroma(persist_directory="data", embedding_function=embedding_model)

# --- Setup free local LLM ---
llm = Ollama(model="phi3")  # You can also use 'llama3.2' or 'mistral'

@app.post("/ask")
async def ask_question(request: Request):
    body = await request.json()
    query = body.get("query", "")

    retriever = vectordb.as_retriever(search_kwargs={"k": 3})
    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    result = qa_chain.run(query)

    return {"response": result}


@app.post("/add-doc")
async def add_document(request: Request):
    body = await request.json()
    text = body.get("text", "")
    if not text:
        return {"error": "No text provided"}
    
    doc = Document(page_content=text)
    vectordb.add_documents([doc])
    vectordb.persist()
    
    return {"message": "Document added successfully!"}
