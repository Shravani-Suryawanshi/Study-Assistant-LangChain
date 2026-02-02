import streamlit as st
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Study Assistant", layout="wide")
st.title("📚 Multi-Tool AI Study Assistant")

# ------------------ API SETUP ------------------


llm = ChatOpenAI(
    model="meta-llama/llama-3-8b-instruct",
    base_url=os.getenv("OPENAI_BASE_URL"),
    temperature=0
)

# ------------------ FILE UPLOAD ------------------
uploaded_file = st.file_uploader("Upload your study PDF", type="pdf")

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    split_documents = text_splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(
        split_documents,
        embeddings
    )

    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    st.success("PDF processed successfully!")

    # ------------------ AGENT LOGIC ------------------

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    def ask_question(question):
        docs = retriever.invoke(question)
        context = format_docs(docs)

        prompt = f"""
You are a helpful study assistant.

Answer in 4-6 clear sentences using ONLY the context below.

Context:
{context}

Question:
{question}

Answer:
"""

        response = llm.invoke(prompt)
        return response.content

    def generate_flashcards(topic):
        docs = retriever.invoke(topic)
        context = format_docs(docs)

        prompt = f"""
Generate 5 flashcards from the context below.

Format:
Q: ...
A: ...

Context:
{context}
"""

        response = llm.invoke(prompt)
        return response.content

    def generate_quiz(topic):
        docs = retriever.invoke(topic)
        context = format_docs(docs)

        prompt = f"""
Generate 5 multiple choice questions.

Format:
Question:
A)
B)
C)
D)
Correct Answer:

Context:
{context}
"""

        response = llm.invoke(prompt)
        return response.content

    def study_agent(user_input):
        user_input_lower = user_input.lower()

        if "flashcard" in user_input_lower:
            return generate_flashcards(user_input)

        elif "quiz" in user_input_lower:
            return generate_quiz(user_input)

        else:
            return ask_question(user_input)

    # ------------------ USER INPUT ------------------

    user_input = st.text_input("Ask a question or request flashcards/quiz:")

    if user_input:
        with st.spinner("Thinking..."):
            result = study_agent(user_input)
        st.write(result)

