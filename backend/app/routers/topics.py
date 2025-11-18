from fastapi import APIRouter, HTTPException, Depends
from ..db import SessionLocal
from ..models import Topic
from ..schemas import TopicCreate
from ..auth import get_current_user

router = APIRouter()

@router.post('/')
def create_topic(payload: TopicCreate, current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    t = Topic(title=payload.title, description=payload.description)
    db.add(t); db.commit(); db.refresh(t)
    return t

@router.get('/')
def list_topics():
    db = SessionLocal()
    return db.query(Topic).all()

@router.delete('/{topic_id}')
def delete_topic(topic_id: int, current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    t = db.query(Topic).get(topic_id)
    if not t: raise HTTPException(404,'Not found')
    db.delete(t); db.commit()
    return {'ok': True}
