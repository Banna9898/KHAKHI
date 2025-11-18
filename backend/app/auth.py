from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from .db import SessionLocal
from .models import User
from passlib.context import CryptContext
from jose import jwt, JWTError
import os
from dotenv import load_dotenv
load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY') or 'secret-key'
ALGORITHM = 'HS256'
ACCESS_MINUTES = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES') or 60)

pwd = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/token')

router = APIRouter()

def get_password_hash(pw: str):
    return pwd.hash(pw)

def verify_password(plain, hashed):
    return pwd.verify(plain, hashed)

def create_access_token(data: dict):
    to_encode = data.copy()
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get('sub')
        if email is None:
            raise HTTPException(status_code=401, detail='Invalid token')
    except JWTError:
        raise HTTPException(status_code=401, detail='Invalid token')
    db = SessionLocal()
    user = db.query(User).filter(User.email==email).first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@router.post('/token')
def login(form: OAuth2PasswordRequestForm = Depends()):
    db = SessionLocal()
    user = db.query(User).filter(User.email==form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    if not user.is_admin and user.approved != 'approved':
        raise HTTPException(status_code=403, detail='User not approved')
    token = create_access_token({'sub': user.email, 'id': user.id, 'is_admin': user.is_admin})
    return {'access_token': token, 'token_type': 'bearer'}
