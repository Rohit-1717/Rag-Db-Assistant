# 🚀 AI Database Assistant

> An intelligent AI-powered platform that enables natural language interaction with databases and real-time job intelligence using RAG, semantic search, and autonomous query planning.

<p align="center">
  <img src="https://img.shields.io/badge/AI-Powered-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/RAG-Enabled-ff69b4?style=for-the-badge" />
  <img src="https://img.shields.io/badge/MongoDB-Query%20Agent-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Multilingual-English%20|%20Hindi%20|%20Hinglish-orange?style=for-the-badge" />
</p>

---

## ✨ What is this?

**AI Database Assistant** is a modern GenAI platform that allows users to:
- Ask questions in natural language
- Get precise answers directly from the database
- Discover latest jobs using AI-powered semantic search
- Interact in English, Hindi, or Hinglish
- Leverage autonomous AI agents to generate and execute MongoDB queries

No hardcoding. No rules. No manual filters.  
Just **pure AI reasoning over your data.**

---

## 🔥 Key Features

### 🧠 AI Database Copilot (Admin)
- Ask *any* question about your database
- AI automatically generates MongoDB queries
- Executes them safely
- Formats human-friendly answers

**Examples**
- Who is the highest paid user?
- Show users from Bangalore
- How many records exist?
- List last 5 entries
- Group by city and show counts

---

### 💼 AI Job Intelligence (User)
- View latest scraped jobs
- Ask questions like:
  - "Which job pays more?"
  - "Show night shift jobs"
  - "Bangalore jobs batao"
- AI responds in the **same language as user input**

---

### 🤖 AI Capabilities

- GPT-4o-mini via OpenRouter
- Autonomous query planning
- Semantic search with embeddings
- Multilingual response support
- Zero hallucination design
- Chat memory
- Context-aware responses

---

### 🌐 Smart Job Scraping

- Scrapes from multiple platforms (Indeed, Apna, etc.)
- Auto runs every 3 hours using cron
- Embeds jobs for semantic search
- Deduplicates & updates in database

---

## 🧬 Architecture

```text
User
  ↓
Streamlit UI
  ↓
AI Agent (LLM)
  ↓
MongoDB Query Generator
  ↓
MongoDB Executor
  ↓
AI Formatter
  ↓
Answer
```

---

## 🗂️ Project Structure

```text
ai-database-assistant/
│
├── app/
│   ├── admin/
│   │   ├── admin_ai_engine.py
│   │   ├── ai_query_planner.py
│   │   ├── ai_answer_formatter.py
│   │   ├── db_executor.py
│   │   └── db_schema.py
│   │
│   ├── db/
│   │   └── mongodb.py
│   │
│   └── rag/
│       ├── job_chain.py
│       ├── job_retriever.py
│       └── llm.py
│
├── scraper/
│   ├── scrape_jobs.py
│   ├── embed_jobs.py
│   └── runner.py
│
├── seed/
│   └── seed_workers.py
│
├── app_streamlit.py
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup

### 1️⃣ Clone Repository

```bash
git clone <repo_url>
cd ai-database-assistant
```

---

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create `.env` file:

```env
OPENROUTER_API_KEY=your_openrouter_key
MONGO_URI=your_mongodb_uri
DB_NAME=your_db_name
```

---

## 🌱 Seed Database

```bash
python3 -m seed.seed_workers
```

---

## 🕷️ Scrape Jobs

```bash
python3 -m scraper.scrape_jobs
python3 -m scraper.embed_jobs
```

---

## ⏰ Enable Auto Scraping (Cron)

```bash
crontab -e
```

Add:

```bash
0 */3 * * * cd /path/to/ai-database-assistant && /path/to/ai-database-assistant/venv/bin/python3 -m scraper.runner >> scraper.log 2>&1
```

---

## ▶️ Run Application

```bash
streamlit run app_streamlit.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧪 Example Queries

### Admin
- Who is the highest paid user?
- Show all records from Delhi
- Group users by city
- Show last 5 entries

### User
- Which job pays more?
- Night shift jobs dikhao
- Bangalore jobs batao

---

## 🛠️ Tech Stack

- Python
- Streamlit
- MongoDB Atlas
- LangChain
- HuggingFace Embeddings
- OpenRouter (GPT-4o-mini)
- Playwright
- BeautifulSoup
- Cron

---

## 🔐 Design Principles

- No hardcoded logic
- No rule-based filtering
- AI-driven query planning
- Strict data grounding
- Clean architecture
- Production-grade structure

---

## 🌟 Vision

To build a universal **AI Data Copilot** that allows any user to interact with any database using natural language — safely, intelligently, and efficiently.

---

## 📜 License

MIT License

---

<p align="center">
  <b>Built with ❤️ by Rohit Vishwakarma</b>
</p>
