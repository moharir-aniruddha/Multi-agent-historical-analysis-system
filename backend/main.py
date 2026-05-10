from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.request_models import HistoricalRequest
from crew import run_historical_analysis

# Initialize FastAPI app
app = FastAPI(
    title="Historical Intelligence API",
    description="AI-powered Historical Policy Analysis System using CrewAI",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Later replace with frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Health Check Route
# =========================

@app.get("/")
def home():
    return {
        "message": "Historical Intelligence API is running successfully"
    }


# =========================
# Analysis Route
# =========================

@app.post("/analyze")
def analyze_history(request: HistoricalRequest):

    result = run_historical_analysis(request.topic)

    return {
        "status": "success",
        "topic": request.topic,
        "report": result
    }