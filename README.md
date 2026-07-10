# SmartNotes AI

An AI-powered study assistant that converts lecture notes and PDFs into well-structured, exam-focused study notes using Google Gemini. The application helps students quickly understand lengthy notes by generating concise summaries, key concepts, definitions, and important exam points.

---

## Features

* Upload lecture notes as a PDF
* Drag and drop PDF upload support
* Extract text from PDFs using `pypdf`
* Generate structured study notes using Google Gemini
* Summarize manually entered notes
* Clean React-based user interface
* FastAPI backend for AI processing
* Secure API key management using environment variables

---

## Tech Stack

### Frontend

* React
* Vite
* CSS

### Backend

* FastAPI
* Python

### AI

* Google Gemini 2.5 Flash

### Libraries

* pypdf
* python-dotenv
* python-multipart

---

## Project Structure

```text
SmartNotesAi/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── .env (not tracked)
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

---

## Application Flow

```text
User Uploads PDF / Notes
            │
            ▼
      React Frontend
            │
            ▼
      FastAPI Backend
            │
            ├── Extract PDF Text (pypdf)
            └── Generate Summary (Gemini API)
                        │
                        ▼
          Structured Study Notes
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Backend

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Start the backend:

```bash
uvicorn main:app --reload
```

---

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Future Improvements

* Generate quizzes from uploaded notes
* Export summaries as PDF
* Support additional document formats
* Authentication and user accounts
* Save summary history
* Multi-language summarization

---

## Author

Developed by **Lingampalli Bhavani** as an AI-powered mini project for learning FastAPI, React, and Generative AI integration.
