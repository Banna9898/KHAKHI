from fastapi import APIRouter, Depends, HTTPException
from ..db import SessionLocal
from ..models import Attempt, User, Topic, Exam
from ..auth import get_current_user

from sqlalchemy import func
router = APIRouter()

@router.get('/dashboard')
def dashboard(current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    users = db.query(func.count(User.id)).scalar()
    topics = db.query(func.count(Topic.id)).scalar()
    exams = db.query(func.count(Exam.id)).scalar()
    attempts = db.query(func.count(Attempt.id)).scalar()
    avg_score = db.query(func.avg(Attempt.score)).scalar() or 0
    return {'users': users, 'topics': topics, 'exams': exams, 'attempts': attempts, 'avg_score': float(avg_score)}
