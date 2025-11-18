from fastapi import APIRouter, HTTPException, Depends, Query
from ..db import SessionLocal
from ..models import Exam, Question, Attempt, User
from ..schemas import ExamCreate, QuestionCreate, AttemptCreate
from ..auth import get_current_user
from sqlalchemy.orm import joinedload
import random, datetime

router = APIRouter()

@router.post('/')
def create_exam(e: ExamCreate, current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    exam = Exam(title=e.title, duration_minutes=e.duration_minutes, topic_id=e.topic_id)
    db.add(exam); db.commit(); db.refresh(exam)
    return exam

@router.get('/')
def list_exams(topic_id: int = Query(None)):
    db = SessionLocal()
    q = db.query(Exam)
    if topic_id:
        q = q.filter(Exam.topic_id==topic_id)
    return q.all()

@router.post('/questions/')
def add_question(q: QuestionCreate, current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    question = Question(exam_id=q.exam_id, text=q.text, options=q.options, correct_index=q.correct_index)
    db.add(question); db.commit(); db.refresh(question)
    return question

@router.get('/{exam_id}/take')
def take_exam(exam_id: int, current=Depends(get_current_user)):
    db = SessionLocal()
    exam = db.query(Exam).options(joinedload(Exam.questions)).get(exam_id)
    if not exam: raise HTTPException(404,'Exam not found')
    # shuffle questions and options for each attempt
    questions = []
    for q in exam.questions:
        opts = list(q.options)
        order = list(range(len(opts)))
        random.shuffle(order)
        shuffled_opts = [opts[i] for i in order]
        new_correct = order.index(q.correct_index)
        questions.append({'id': q.id, 'text': q.text, 'options': shuffled_opts, 'correct_index': new_correct})
    return {'exam': {'id': exam.id, 'title': exam.title, 'duration_minutes': exam.duration_minutes}, 'questions': questions}

@router.post('/attempts/')
def submit_attempt(a: AttemptCreate, current=Depends(get_current_user)):
    db = SessionLocal()
    exam = db.query(Exam).options(joinedload(Exam.questions)).get(a.exam_id)
    if not exam: raise HTTPException(404,'Exam not found')
    total = len(exam.questions)
    score = 0
    # Here we assume answers align with exam.questions order; a production app should include question IDs
    for q_obj, ans_idx in zip(exam.questions, a.answers):
        if ans_idx == q_obj.correct_index:
            score += 1
    attempt = Attempt(user_id=current.id, exam_id=a.exam_id, finished_at=datetime.datetime.utcnow(), score=score, total=total, answers=a.answers)
    db.add(attempt); db.commit(); db.refresh(attempt)
    return {'score': score, 'total': total, 'percentage': round(score/total*100 if total else 0,2)}

@router.get('/{exam_id}/history')
def exam_history(exam_id: int, current=Depends(get_current_user)):
    db = SessionLocal()
    attempts = db.query(Attempt).filter(Attempt.exam_id==exam_id, Attempt.user_id==current.id).all()
    return attempts
