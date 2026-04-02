from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from models.forgetting_model import ForgettingCurveModel
from models.productivity_model import ProductivityModel
from models.burnout_model import BurnoutModel
from models.pattern_analyzer_model import PatternAnalyzer
from models.recommendation_engine import RecommendationEngine
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Personal Cognitive Digital Twin")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for now)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -----------------------------
# Pydantic models for request validation
# -----------------------------
class RevisionData(BaseModel):
    topic: str
    last_revision: str  # YYYY-MM-DD
    revisions: int

class DailyProductivityData(BaseModel):
    actual_study_time: float
    planned_study_time: float
    completed_tasks: int
    planned_tasks: int
    deep_work_sessions: int
    planned_sessions: int

class WeeklyBurnoutData(BaseModel):
    sleep: float
    productivity: float
    tasks_missed: int
    mood: float

class StudySession(BaseModel):
    date: str
    subject: str
    duration: float
    hour: int

class TaskHistory(BaseModel):
    date: str
    subject: str
    completed: bool

class CognitiveRequest(BaseModel):
    revision_history: List[RevisionData]
    daily_productivity: DailyProductivityData
    weekly_burnout: List[WeeklyBurnoutData]
    study_sessions: List[StudySession]
    task_history: List[TaskHistory]

# -----------------------------
# Initialize all models
# -----------------------------
forgetting_model = ForgettingCurveModel()
productivity_model = ProductivityModel()
burnout_model = BurnoutModel()
pattern_analyzer = PatternAnalyzer()
recommendation_engine = RecommendationEngine()

# -----------------------------
# API Endpoint
# -----------------------------
@app.post("/analyze")
def analyze_cognitive_data(request: CognitiveRequest):
    

    # Forgetting
    revision_result = forgetting_model.analyze_revision_history(
        [r.dict() for r in request.revision_history]
    )

    # Productivity
    productivity_result = productivity_model.analyze_daily_productivity(
        request.daily_productivity.dict()
    )

    # Burnout
    burnout_result = burnout_model.analyze_burnout(
        [b.dict() for b in request.weekly_burnout]
    )

    # Pattern analysis
    pattern_result = pattern_analyzer.analyze_patterns(
        [s.dict() for s in request.study_sessions],
        [t.dict() for t in request.task_history]
    )

    # Recommendations
    recommendations = recommendation_engine.generate_recommendations(
        revision_result, productivity_result, burnout_result, pattern_result
    )
    

    # Consolidated response
    return {
        "memory_analysis": revision_result,
        "productivity": productivity_result,
        "burnout": burnout_result,
        "study_patterns": pattern_result,
        "recommendations": recommendations
    }

# -----------------------------
# SESSION STORAGE (ADD THIS)
# -----------------------------
sessions_db = []


# -----------------------------
# SESSION ROUTES (ADD THIS)
# -----------------------------

@app.post("/sessions")
def add_session(session: StudySession):
    sessions_db.append(session.dict())
    return {"message": "Session added successfully"}


@app.get("/sessions")
def get_sessions():
    return sessions_db