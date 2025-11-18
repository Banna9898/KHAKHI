from fastapi import APIRouter, HTTPException, Depends
from ..db import SessionLocal
from ..models import User, Attempt
from ..schemas import UserCreate, UserOut
from ..auth import get_password_hash, get_current_user

router = APIRouter()

@router.post('/', response_model=UserOut)
def register(u: UserCreate):
    db = SessionLocal()
    existing = db.query(User).filter(User.email==u.email).first()
    if existing:
        raise HTTPException(400, 'Email exists')
    user = User(name=u.name, mobile=u.mobile, email=u.email, password_hash=get_password_hash(u.password))
    db.add(user); db.commit(); db.refresh(user)
    return user

@router.get('/me', response_model=UserOut)
def me(current=Depends(get_current_user)):
    return current

@router.get('/', response_model=list[UserOut])
def list_users(current=Depends(get_current_user)):
    # admin only
    if not current.is_admin:
        raise HTTPException(403, 'admin only')
    db = SessionLocal()
    return db.query(User).all()

@router.post('/{user_id}/approve')
def approve_user(user_id: int, current=Depends(get_current_user)):
    if not current.is_admin:
        raise HTTPException(403,'admin only')
    db = SessionLocal()
    u = db.query(User).get(user_id)
    if not u: raise HTTPException(404,'Not found')
    u.approved = 'approved'
    db.commit()
    return {'ok': True}
