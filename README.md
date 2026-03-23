# Smart Education – AI-Based Student Learning Assistant

Full-stack web app with:
- **Frontend:** React + Vite
- **Backend:** FastAPI
- **Database:** SQLite (auto-created)
- **AI Q&A:** TF-IDF + cosine similarity over CSV dataset

## Features

- Signup/Login (JWT auth + hashed passwords)
- Dashboard with:
  - Welcome message
  - Ask Question (English Grammar, Aptitude, Logical & Reasoning)
  - Question history cards with timestamp
- Quiz page:
  - 3 categories
  - 10 modules per category
  - 20 MCQs per module
  - Score calculation and save
- Score board page:
  - Attempt history
  - Highest score

---

## Project Structure

```
backend/
  app/
    main.py
    models.py
    schemas.py
    security.py
    ai_service.py
    quiz_data.py
    database.py
    config.py
  data/
    kaggle_qa_sample.csv
  requirements.txt
  .env.example

frontend/
  src/
    components/
    pages/
    App.jsx
    api.js
    styles.css
  package.json
  .env.example
```

---

## 1) Backend Setup (FastAPI)

From project root:

```bash
cd backend
python -m venv .venv
```

### Windows (cmd)
```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create env file:

```bash
copy .env.example .env
```

Run server:

```bash
uvicorn app.main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

---

## 2) Frontend Setup (React + Vite)

From project root:

```bash
cd frontend
npm install
```

Create env file:

```bash
copy .env.example .env
```

Run frontend:

```bash
npm run dev
```

Frontend URL usually: `http://127.0.0.1:5173`

---

## API Overview

- `POST /auth/signup`
- `POST /auth/login`
- `GET /me`
- `POST /questions/ask`
- `GET /questions/history`
- `GET /quiz/module?category=...&module_name=...`
- `POST /quiz/submit`
- `GET /scores`

Protected routes require:

```http
Authorization: Bearer <token>
```

---

## SQLite Schema (auto-created)

- **users**: id, name, email, password_hash
- **questions_history**: id, user_id, question, answer, timestamp
- **quiz_scores**: id, user_id, module_name, score, total_marks, date

---

## Sample Kaggle Dataset CSV Format

File: `backend/data/kaggle_qa_sample.csv`

Required columns:
- `question`
- `answer`
- `category`

Example:

```csv
question,answer,category
What is a noun?,A noun is a word that names a person place thing or idea.,English Grammar
What is 20 percent of 150?,20 percent of 150 is 30.,Aptitude
What comes next in series 2 4 8 16?,The next number is 32.,Logical & Reasoning
```

---

## Security Notes

- Passwords hashed using `passlib` + bcrypt
- JWT token authentication (`python-jose`)
- Protected routes on backend and frontend
- Environment variable support via `.env`

---

## Run Commands

### Backend

```bash
cd backend
python -m uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm run dev
```


