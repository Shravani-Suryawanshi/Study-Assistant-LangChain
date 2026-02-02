#   AI Study Assistant  
# Multi-Tool RAG-Based Learning Companion

The AI Study Assistant is a Retrieval-Augmented Generation (RAG) system that allows users to upload study PDFs and interact with them using multiple AI-powered tools.

The system can:

- Answer questions from your PDF
- Generate flashcards
- Create multiple-choice quizzes

Built using:
- LangChain
- FAISS vector database
- HuggingFace embeddings
- LLaMA 3 (via OpenRouter)
- Streamlit interface

---

#  Features

# 1. PDF Question Answering
Ask questions about your uploaded study material.
The system retrieves relevant content and answers using only document context.

#  2. Flashcard Generator
Automatically generates:
- 5 Q&A flashcards
- Based on retrieved study material

# 3. Quiz Generator
Creates:
- 5 multiple-choice questions
- Includes correct answers
- Based strictly on uploaded PDF

# 4. Smart Tool Routing
The system automatically detects intent:
- If query contains "flashcard" → Flashcard tool
- If query contains "quiz" → Quiz tool
- Otherwise → Standard Q&A

---

#  System Architecture

#  Document Processing
- Upload PDF
- Load using PyPDFLoader
- Split using RecursiveCharacterTextSplitter
- Create embeddings using sentence-transformers

#  Vector Database
- FAISS local vector store
- Efficient semantic search
- Top-k retrieval (k=4)

#  Retrieval-Augmented Generation (RAG)
- Retrieve relevant chunks
- Inject context into LLM prompt
- Generate structured outputs

#  LLM Layer
- Model: meta-llama/llama-3-8b-instruct
- Temperature: 0 (focused academic responses)

---

#  Project Structure

AI-STUDY-ASSISTANT/
│
├── app.py
├── Study Assistant.ipynb
├── README.md
└── requirements.txt

---

#  Installation

1️⃣ Clone the repository:

    git clone <your-repo-link>
    cd AI-STUDY-ASSISTANT

2️⃣ Install dependencies:

    pip install -r requirements.txt

3️⃣ Set your API credentials:

    export OPENAI_API_KEY=your_api_key
    export OPENAI_BASE_URL=https://openrouter.ai/api/v1

4️⃣ Run the app:

    streamlit run app.py

---

#  Example Use Cases

- Exam revision
- Quick concept summaries
- Practice MCQs before tests
- Interactive textbook companion
- Academic productivity tool

---

#  Important

Do NOT hardcode API keys before pushing to GitHub.
Use environment variables instead.

---

#  Future Improvements

- Add conversational memory
- Add difficulty-level quiz generation
- Add answer explanation mode
- Add multi-PDF support
- Deploy as SaaS learning tool

---


