# OmarBench

**OmarBench** is an LLM benchmark platform developed by **Omar** for evaluating large language models on real-world reasoning and coding tasks.

---

## What It Benchmarks

| Category | Code | Description |
|---|---|---|
| Code Generation | CG | Writing correct, functional code |
| Logical Reasoning | LR | Syllogisms, causal inference, propositional logic |
| Math Problems | MP | Arithmetic, algebra, probability |
| Language Understanding | LU | Sentiment, coreference, reading comprehension |

Difficulty levels: **Easy · Medium · Hard**

---

## Project Structure

```
OmarBench/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── schemas.py           # Pydantic models
│   │   ├── crud.py              # Database queries
│   │   ├── database.py          # DB connection
│   │   └── routers/
│   │       ├── landing.py       # GET /
│   │       ├── leaderboard.py   # GET /leaderboard/*
│   │       ├── hallucination.py # GET /hallucination/*
│   │       ├── scenarios.py     # GET /scenarios/*
│   │       ├── footer.py        # GET /footer
│   │       └── info.py          # GET /info
│   ├── mock_main.py             # Standalone mock backend (no DB needed)
│   ├── scripts/
│   │   └── init_db.py           # Initialize PostgreSQL schema
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
├── frontend/
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.jsx
│       ├── index.jsx
│       ├── tailwind.css
│       ├── services/
│       │   └── api.js           # Axios API calls
│       └── components/
│           ├── Landing.jsx               # Hero section
│           ├── Leaderboard.jsx           # Core task rankings
│           ├── HallucinationLeaderboard.jsx  # Hallucination track
│           ├── ScenariosTree.jsx         # Dataset explorer
│           ├── Info.jsx                  # Model & repo info
│           ├── Footer.jsx                # Credits & links
│           ├── MotionBackground.jsx      # Animated background + watermark
│           ├── Table.jsx                 # Reusable sortable table
│           └── Legend.jsx                # Code legend
├── docker-compose.yml
└── README.md
```

---

## Running Locally (Quick — No Database)

```bash
# 1. Start the mock backend (no database required)
cd backend
python3 mock_main.py

# 2. Start the frontend (in a new terminal)
cd frontend
npm install
npm start
```

Then open **http://localhost:3000**

---

## Running with Docker (Full Stack)

```bash
# Copy and fill in your DB credentials
cp backend/.env.example backend/.env

# Start everything
docker-compose up
```

Initialize the database schema once:
```bash
python3 backend/scripts/init_db.py
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, Tailwind CSS, Framer Motion |
| Backend | FastAPI, Python 3.11 |
| Database | PostgreSQL 15 |
| Containerization | Docker, Docker Compose |

---

## Features

- Filterable leaderboard by task category and difficulty
- Click any model name to see per-question pass/fail breakdown
- Detailed category × difficulty breakdown table
- Hallucination Detection leaderboard (factual vs. abstract)
- Interactive scenario explorer with expandable question lists
- Animated purple gradient background with **OMAR** watermark
- Fully responsive design

---

## Developed by Omar
