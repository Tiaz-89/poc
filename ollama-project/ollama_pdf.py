from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import ollama

def load_pdf(pdf_path):
  reader=PdfReader(pdf_path)
  text=""
  for page in reader.pages:
    text+=page.extract_text()+"\n"
  return text

def create_chunks(text):
  splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
  return splitter.split_text(text)

embedding_model=SentenceTransformer("all-MiniLM-L6-v2")
# embeddings = embedding_model.encode(chunks, show_progress_bar=True)

text = load_pdf("D:/Downloads/Module.pdf")
chunks = create_chunks(text)
embeddings = embedding_model.encode(chunks, show_progress_bar=True)
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

def retrieve_context(query, k=3):
  query_embedding = embedding_model.encode([query])
  distances, indices = index.search(np.array(query_embedding),k)
  results=[]
  for idx in indices[0]:
    results.append(chunks[idx])
  return results

def ask_llm(question, context):
  prompt=f"""
  you are a document assistant.
  Answer ONLY using the context.
  Context: {context}
  Question: {question}
  """
  response = ollama.chat(model='gemma3:4b', messages=[{"role":"user", "content":prompt}])
  return response['message']['content']

def rag_agent(question):
  contexts = retrieve_context(question)
  combined_context = "\n\n".join(contexts)
  answer = ask_llm(question, combined_context)
  return answer

question = input("Ask Question: ")
print(rag_agent(question))