# Portfolio Frontend

Single-page portfolio website for **Rohit Jana** — B.Tech CSE student focused on Generative AI, AI agents, and machine learning.

**[🌐 Live Site](https://protfolio-website-blush-omega.vercel.app/)**

## 🛠 Tech Stack

- HTML5
- Tailwind CSS (via CDN)
- Google Fonts (Space Grotesk, Space Mono, Syne, IBM Plex Mono, Outfit, Plus Jakarta Sans)
- [Lenis](https://github.com/studio-freight/lenis) smooth-scroll
- Vanilla JavaScript (no build step)

## 📁 Structure

```
website/
├── index.html    # Main portfolio page
├── profile.jpg   # Hero portrait
└── README.md     # This file
```

## 🧩 Sections (in order)

| Section | Anchor | Highlights |
|---------|--------|------------|
| Hero | `#hero` | Name, tagline, location, "Seeking Generative AI, AI Agent & AI/ML Engineer Roles", AI agent trigger button |
| Tape Ribbons | — | Marquee ticker with skills & socials |
| About | `#about` | Professional profile, design philosophy, location & contact |
| Skills | `#skills` | Programming & Analytics, Data Science & ML, Generative AI & LLM Engineering, Databases & Web, Tools & Platforms |
| Projects | `#projects` | Semantic LLM Gateway, FaceLog-AI (AI Attendance) |
| Experience | `#experience` | IBM AI/ML Intern, Deloitte Data Analytics Virtual Intern |
| Education | `#education` | B.Tech CSE, Brainware University (CGPA 8.5/10) |
| Hackathons | `#hackathons` | SECOM-2024, Lingo.dev, seminars |
| Certifications | `#certifications` | NVIDIA GenAI, AI Builders Hackathon, Open Source Connect India |
| Contact | `#contact` | Email, GitHub, LinkedIn, location |

## 🎨 Design

- Dark brutalist aesthetic (`#050505` noir / `#000000` pitch palette)
- Monospace brand typography with display headings
- Scroll-reveal animations, 3D tilt cards, cursor glow, scroll progress bar
- Mobile-first responsive breakpoints: `<640px`, `<1024px`, `>=1280px`

## 🚀 Local Development

No installation required — it's a static HTML file with Tailwind loaded from CDN.

```bash
cd website

# Option 1: open directly
start index.html   # Windows
open index.html    # macOS

# Option 2: serve locally (Python)
python -m http.server 8000
# → http://localhost:8000/index.html
```

## 🤖 AI Chat Widget

The floating **Rohit.AI** drawer calls the backend at `POST /chat`. Default base URL: `http://127.0.0.1:8000`.

Override in `index.html` or via:

```js
window.ROHIT_AI_API_BASE_URL = 'https://your-backend-url';
```

See [`../ai_backend/README.md`](../ai_backend/README.md) for backend setup.
