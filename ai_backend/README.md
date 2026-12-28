# AI Portfolio Backend

RAG-powered AI assistant for Rohit Jana's portfolio. Built with **FastAPI**, **LangChain**, **Groq**, and **ChromaDB**. Answers recruiter-style questions about Rohit's skills, projects, internships, and experience.

**[🌐 Live Site](https://protfolio-website-blush-omega.vercel.app/)** · **[🐙 GitHub](https://github.com/Rohitjana9098/Protfolio.git)**

## 🛠 Tech Stack

- FastAPI — web framework + `/chat` endpoint
- LangChain / LangChain-Groq — LLM chaining (`openai/gpt-oss-120b`)
- LangChain-Chroma + sentence-transformers — vector store & embeddings
- pypdf — resume PDF parsing
- python-dotenv — environment configuration

## 📁 Structure

```
ai_backend/
├── app/
│   ├── main.py           # FastAPI app, CORS, POST /chat
│   ├── chat.py           # RAG chat logic + CLI test loop
│   └── rag/
│       ├── __init__.py
│       ├── document_loader.py   # PDF loading
│       ├── text_splitter.py     # chunking
│       ├── vector_store.py      # ChromaDB setup
│       └── retriever.py         # semantic retrieval
├── data/
│   └── Rohit_Jana_Resuma.pdf    # resume source for RAG
├── requirements.txt      # Python dependencies
├── .env                  # API keys (NOT committed)
└── README.md             # This file
```

## 🔌 API

### `POST /chat`

Body:
```json
{ "question": "What is Rohit's tech stack?" }
```

Response:
```json
{ "answer": "Rohit's core tech stack includes ..." }
```

### `GET /`

Health check returning a welcome message.

## ⚙️ Setup

```bash
cd ai_backend

# 1. Create & activate virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env (copy values you own — do NOT commit real keys)
# Required variables:
#   GROQ_API_KEY=your_groq_api_key
#   HUGGINGFACEHUB_API_TOKEN=your_huggingface_token

# 4. Run the server
uvicorn app.main:app --reload --port 8000
```

The server will be available at `http://127.0.0.1:8000`. Interactive docs at `http://127.0.0.1:8000/docs`.

### Environment Variables (`.env`)

Create `ai_backend/.env` with:

```
GROQ_API_KEY=gsk_******************************
HUGGINGFACEHUB_API_TOKEN=hf_******************************
```

> ⚠️ Never commit real API keys. `.env` is gitignored.

## 🧪 RAG Pipeline

1. **Load** `data/Rohit_Jana_Resuma.pdf` (pypdf)
2. **Split** into chunks (LangChain text splitter)
3. **Embed** with sentence-transformers
4. **Store** in ChromaDB
5. **Retrieve** top-k relevant chunks for a question
6. **Generate** answer via Groq LLM with a portfolio-specific system prompt

Test the chat locally via the CLI:

```bash
python -m app.chat
# Type 'exit' to quit
```

## 🔗 Connecting the Frontend

The portfolio frontend (`website/index.html`) calls `POST /chat`. Default base URL: `http://127.0.0.1:8000`.

Override in the frontend:

```js
window.ROHIT_AI_API_BASE_URL = 'https://your-backend-url';
```

## 🚀 Deployment

Deploy the FastAPI app to any platform supporting Python (Railway, Render, Fly.io, VPC, etc.), then set `ROHIT_AI_API_BASE_URL` on the frontend to the deployed backend URL.
