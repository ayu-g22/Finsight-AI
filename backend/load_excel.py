import pandas as pd
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma

embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def load_excel_to_vectorstore(filepath="finacials.xlsx"):
    print("Loading Excel data...")
    df = pd.read_excel(filepath)

    # Convert DataFrame to text
    text_data = ""
    for col in df.columns:
        text_data += f"{col}: " + " ".join([str(x) for x in df[col].tolist()]) + "\n"

    # Split text into chunks
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text_data)

    vectordb = Chroma(persist_directory="data", embedding_function=embedding_model)
    vectordb.add_texts(chunks)
    vectordb.persist()
    print("Data successfully embedded!")

if __name__ == "__main__":
    load_excel_to_vectorstore("finacials.xlsx")
