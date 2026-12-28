# Rohit Jana — Portfolio Website

> Personal portfolio website of **Rohit Jana**, B.Tech Computer Science & Engineering student focused on Generative AI, AI agents, and machine learning. Features a responsive single-page frontend plus a RAG-powered AI chat assistant backend.

**[🌐 Live Site](https://protfolio-website-blush-omega.vercel.app/)** · **[🐙 GitHub](https://github.com/Rohitjana9098/Protfolio.git)** · **[📧 Contact](mailto:rohitjana9098@gmail.com)** · **[💼 LinkedIn](https://www.linkedin.com/in/rohit9098)**

---

## 📖 About

This repository hosts Rohit Jana's personal portfolio website — a dark-mode, brutalist-inspired single-page site showcasing his skills, projects, internships, education, certifications, and contact information. A standout feature is the floating **Rohit.AI** chat widget: a RAG (Retrieval-Augmented Generation) assistant backed by a FastAPI service that answers recruiter-style questions about Rohit's work using his resume and portfolio knowledge base.

## 🛠 Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Frontend** | HTML5, Tailwind CSS (CDN), Google Fonts, Lenis smooth-scroll, vanilla JS |
| **Backend** | FastAPI, LangChain, LangChain-Groq, LangChain-Chroma, sentence-transformers, pypdf, python-dotenv |
| **LLM / Embeddings** | Groq (`openai/gpt-oss-120b`), HuggingFace sentence-transformers |
| **Vector Store** | ChromaDB |
| **Resume Source** | `ai_backend/data/Rohit_Jana_Resuma.pdf` |
| **Deployment** | Vercel (frontend) |

## 📁 Project Structure

```
Protfolio/
├── README.md                 # This file — project overview
├── brain.md                  # Agent memory / project context for AI contributors
├── package.json              # Frontend dependency manifest
├── package-lock.json
├── .gitignore
├── website/                  # Frontend (single-page portfolio)
│   ├── index.html            # Main portfolio page (Tailwind + vanilla JS)
│   ├── profile.jpg           # Hero portrait
│   └── README.md             # Frontend-specific documentation
├── ai_backend/               # Backend (RAG-powered AI assistant)
│   ├── app/
│   │   ├── main.py           # FastAPI app + /chat endpoint
│   │   ├── chat.py           # RAG chat logic (Groq LLM)
│   │   └── rag/              # RAG pipeline (load, split, embed, retrieve)
│   │       ├── __init__.py
│   │       ├── document_loader.py
│   │       ├── text_splitter.py
│   │       ├── vector_store.py
│   │       └── retriever.py
│   ├── data/
│   │   └── Rohit_Jana_Resuma.pdf
│   ├── requirements.txt      # Python dependencies
│   ├── .env                  # Environment variables (GROQ_API_KEY, etc.)
│   └── README.md             # Backend-specific documentation
└── .venv/ .venv-1/           # Python virtual environments (local)
```

## ✨ Features

- **Responsive single-page design** — mobile-first breakpoints (`<640px`, `<1024px`, `>=1280px`)
- **Sections**: Hero, About, Skills (5 categories), Projects, Experience, Education, Hackathons, Certifications, Contact
- **Rohit.AI chat widget** — floating AI assistant that answers questions about skills, projects, internships, and experience via a RAG pipeline
- **Semantic caching & complexity routing** (Semantic LLM Gateway project) and **dual-biometric attendance** (FaceLog-AI) showcased as featured projects
- **IBM AI/ML internship** & **Deloitte Data Analytics virtual internship** highlighted
- **NVIDIA GenAI certificate** and other certifications displayed
- **Smooth scroll** (Lenis), scroll-reveal animations, 3D tilt cards, marquee ticker strips

## 🚀 Getting Started

### Frontend (website)

The frontend is a static HTML file with Tailwind CSS loaded via CDN — no build step required.

```bash
# Open the portfolio locally
cd website
# Serve with any static server, e.g. Python:
python -m http.server 8000
# Then open http://localhost:8000/index.html
```

Or simply open `website/index.html` directly in your browser.

### Backend (ai_backend)

```bash
cd ai_backend

# Create & activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create a .env file with your API keys (see .env.example or ai_backend/README.md)
# Required: GROQ_API_KEY, HUGGINGFACEHUB_API_TOKEN

# Run the FastAPI server
uvicorn app.main:app --reload --port 8000
```

The chat endpoint is `POST /chat` with body `{ "question": "..." }`.

### Connecting frontend to backend

The frontend AI widget calls `http://127.0.0.1:8000/chat` by default. Override via:

```js
window.ROHIT_AI_API_BASE_URL = 'https://your-backend-url';
```

## 🌐 Deployment

- **Frontend**: Deployed on [Vercel](https://vercel.com) — connect this repo and set the root directory to `/website` (or deploy the static `index.html`).
- **Backend**: Deploy the FastAPI app (e.g., Railway, Render, Fly.io, or a VPC) and update `ROHIT_AI_API_BASE_URL` on the frontend.

## 📬 Contact

- **Email**: [rohitjana9098@gmail.com](mailto:rohitjana9098@gmail.com)
- **GitHub**: [github.com/Rohitjana9098](https://github.com/Rohitjana9098)
- **LinkedIn**: [linkedin.com/in/rohit9098](https://www.linkedin.com/in/rohit9098)
- **Location**: Hooghly / Kolkata, West Bengal, India

---

*Seeking entry-level Generative AI, AI Agent, or AI/ML Engineer roles.*