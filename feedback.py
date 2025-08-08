from fastapi import APIRouter
from pydantic import BaseModel
from services.nlp_analysis import analyze_feedback

router = APIRouter()
class Feedback(BaseModel): #single level inhritance
    user_id: str
    text: str

@router.post("/analyze")
def feedback_analy(feedback: Feedback):
    return analyze_feedback(feedback.text)