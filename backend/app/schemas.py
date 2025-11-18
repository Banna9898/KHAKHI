from pydantic import BaseModel, EmailStr
from typing import List, Optional
import datetime

class UserCreate(BaseModel):
    name: str
    mobile: Optional[str]
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    approved: str
    is_admin: bool
    class Config:
        orm_mode = True

class TopicCreate(BaseModel):
    title: str
    description: Optional[str]

class ExamCreate(BaseModel):
    title: str
    duration_minutes: int
    topic_id: int

class QuestionCreate(BaseModel):
    exam_id: int
    text: str
    options: List[str]
    correct_index: int

class AttemptCreate(BaseModel):
    exam_id: int
    answers: List[int]
