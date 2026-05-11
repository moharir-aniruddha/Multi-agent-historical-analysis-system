# Historical Intelligence & Policy Analysis System

An AI-powered multi-agent historical analysis platform built using CrewAI, FastAPI, React, and Groq LLMs.

The system performs deep historical research and policy analysis on historical kingdoms, empires, rulers, and political systems. It uses multiple AI agents collaborating together to generate structured intelligence reports containing governance insights, military strategies, economic observations, risk analysis, and modern leadership lessons.

---

# Project Overview

This project demonstrates the implementation of a real-world multi-agent AI architecture using CrewAI.

The application allows users to enter any historical topic such as:

- Mughal Empire
- Adilshahi Sultanate
- Maurya Empire
- Roman Empire
- Ottoman Empire

The system then:

1. Performs historical research using AI agents
2. Analyzes policies and governance decisions
3. Generates a professionally structured intelligence report
4. Displays the report in a modern React-based dashboard UI

The backend is developed using FastAPI and the frontend is built using React + Tailwind CSS.

---

# Key Highlights

- Multi-Agent AI workflow using CrewAI
- FastAPI backend architecture
- React + Tailwind frontend dashboard
- Markdown-based intelligence report generation
- Groq LLM integration using Llama models
- Structured historical policy analysis
- Professional project architecture suitable for portfolio and interviews

---

# Features

- AI-powered historical research system
- Multi-agent orchestration using CrewAI
- Historical policy and governance analysis
- Structured intelligence report generation
- Markdown-formatted report rendering
- FastAPI REST API backend
- Modern React dashboard UI
- Real-time frontend-backend integration
- Responsive and clean user interface
- Groq LLM integration using open-source Llama models

---

# Multi-Agent Architecture

The system uses a collaborative multi-agent workflow where each agent performs a specialized responsibility.

## Agent 1 — Historical Research Agent

Responsibilities:

- Research historical events and timelines
- Collect governance and policy information
- Identify military, political, and economic patterns
- Gather factual historical insights

## Agent 2 — Historical Policy Analysis Agent

Responsibilities:

- Analyze governance strategies
- Evaluate leadership effectiveness
- Identify strategic successes and failures
- Generate modern leadership lessons
- Create the final intelligence report in Markdown format

---

# Tech Stack

## Backend

- FastAPI
- Python
- CrewAI
- Groq API
- Pydantic
- Uvicorn

## Frontend

- React.js
- Tailwind CSS
- Axios
- React Markdown

## AI & LLM

- CrewAI Multi-Agent Framework
- Llama 3 Models (via Groq)

---
# Screenshots

## Multi-Agent Architecture

![Architecture](assets/system_architecture.png)

---

## Output Dashboard

![Output UI](assets/report.png)

---

# Folder Structure

```text
Multi-agent-historical-analysis-system/
│
├── backend/
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   │
│   ├── main.py
│   ├── crew.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── assets/
│   ├── architecture.png
│   └── output-ui.png
│
└── README.md
```

---

# Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/moharir-aniruddha/Multi-agent-historical-analysis-system.git
```

---

## 2. Setup Backend

Move into backend directory:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 3. Configure Environment Variables

Create a `.env` file inside backend directory.

Example:

```env
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

---

## 4. Run FastAPI Backend

```bash
uvicorn main:app --reload
```

Backend will start on:

```text
http://127.0.0.1:8000
```

---

## 5. Setup Frontend

Move into frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run frontend:

```bash
npm run dev
```

Frontend will start on:

```text
http://localhost:5173
```
