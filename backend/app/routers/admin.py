from fastapi import APIRouter, Depends, HTTPException
from ..auth import get_current_user
from ..db import SessionLocal
from ..models import User, Topic, Exam, Question
router = APIRouter()

@router.get('/stats')
def stats(current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    return {
        'users': db.query(User).count(),
        'topics': db.query(Topic).count(),
        'exams': db.query(Exam).count(),
        'questions': db.query(Question).count(),
    }
