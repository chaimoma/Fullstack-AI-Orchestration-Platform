# 🤖 Hybrid-Analyzer: AI Orchestration Platform

**Hybrid-Analyzer** is a full-stack application designed to automate media monitoring. It orchestrates two powerful AI services: **Hugging Face** (for Zero-Shot Classification) and **Google Gemini** (for contextual summarization and sentiment analysis).

Built as part of the **Simplon Academy** curriculum, this project demonstrates the integration of external AI APIs into a secure, containerized web application.

-----

## 🚀 Features

  * **Zero-Shot Classification**: Categorizes text (Finance, IT, RH, etc.) using the `facebook/bart-large-mnli` model without specific training.
  * **Contextual Summarization**: Generates summaries via Gemini API using the category from Hugging Face as context.
  * **Sentiment Analysis**: Detects the tone (Positive, Neutral, Negative) of the content.
  * **Secure Authentication**: JWT-based login and registration system.
  * **Persistence**: Stores user data and (optionally) analysis logs in PostgreSQL.
  * **Dockerized**: Easy deployment using Docker and Docker Compose.

-----

## 🛠 Tech Stack

| Component | Technology |
| :--- | :--- |
| **Backend** | Python 3.11, FastAPI, SQLAlchemy |
| **Frontend** | HTML, CSS, JavaScript |
| **Database** | PostgreSQL 15 |
| **AI Models** | Hugging Face (BART), Google Gemini |
| **DevOps** | Docker, Docker Compose |
| **Auth** | JWT (JSON Web Tokens), Bcrypt |

-----

## 📁 Project Structure

```text
Fullstack-AI-Orchestration-Platform/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI routes & Orchestration logic
│   │   ├── auth.py          # JWT & Password hashing
│   │   ├── database.py      # SQLAlchemy models & DB config
│   │   └── .env             # API Keys (Gemini, HF, Database URL)
│   ├── tests/               # Unit tests (Pending)
│   └── Dockerfile
├── frontend/
│   ├── index.html           # Landing page
│   ├── login.html           # Auth pages
│   ├── analyze.html         # Main AI Dashboard
│   ├── main.js              # Frontend logic & API calls
│   ├── style.css            # Dark mode & UI
│   └── Dockerfile
└── docker-compose.yml       # Orchestrates DB, Backend, and Frontend       
```

-----

## ⚙️ Installation & Setup

### 1\. Prerequisites

  * Ubuntu 24.04 LTS (recommended)
  * Docker & Docker Compose
  * API Keys for [Hugging Face](https://huggingface.co/settings/tokens) and [Google Gemini](https://aistudio.google.com/)

### 2\. Environment Variables

Create a `.env` file in `backend/app/`:

```env
DATABASE_URL=postgresql://orche_user:12345678@db:5432/Orchestration_ai
SECRET_KEY=your_super_secret_jwt_key
GEMINI_TOKEN=your_gemini_api_key
HF_TOKEN=your_huggingface_api_key
```

### 3\. Running with Docker

```bash
# Clone the repo
git clone https://github.com/chaimoma/Fullstack-AI-Orchestration-Platform
cd Fullstack-AI-Orchestration-Platform

# Build and start the containers
docker-compose up --build
```

The services will be available at:

  * **Frontend**: `http://localhost:8080`
  * **Backend API**: `http://localhost:8000`

-----

## 📡 API Endpoints

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/register` | Create a new user account | No |
| `POST` | `/login` | Get a JWT access token | No |
| `POST` | `/analyze` | Run HF + Gemini orchestration | **Yes (JWT)** |

-----

## 🚧 Roadmap & Future Improvements

  - [ ] Implement unit tests using Pytest and Mocks (HF/Gemini).
  - [ ] Add a history table to save previous analyses.
  - [ ] Migrate the frontend to React/Next.js for better state management.

-----

## 👩‍💻 Author

**Chaima Zbairi**
Full-stack Developer & AI Student at Simplon Academy.

---
