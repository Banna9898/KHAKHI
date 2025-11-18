from .db import SessionLocal
from .models import User, Topic, Exam, Question
from .auth import get_password_hash

def seed_admin():
    db = SessionLocal()
    admin = db.query(User).filter(User.email=='admin@cbt.com').first()
    if not admin:
        a = User(name='Admin', email='admin@cbt.com', mobile='', password_hash=get_password_hash('admin123'), is_admin=True, approved='approved')
        db.add(a); db.commit()
    # sample topic/exam/questions
    t = db.query(Topic).filter(Topic.title=='General Knowledge').first()
    if not t:
        t = Topic(title='General Knowledge', description='Sample topic')
        db.add(t); db.commit(); db.refresh(t)
        ex = Exam(title='Sample Exam', duration_minutes=10, topic_id=t.id)
        db.add(ex); db.commit(); db.refresh(ex)
        q1 = Question(exam_id=ex.id, text='Capital of France?', options=['Paris','London','Berlin','Rome'], correct_index=0)
        q2 = Question(exam_id=ex.id, text='2+2=?', options=['3','4','5','6'], correct_index=1)
        db.add_all([q1,q2]); db.commit()
