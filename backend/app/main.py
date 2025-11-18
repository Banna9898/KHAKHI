from fastapi import FastAPI
from . import db, seed
from .routers import auth, users, topics, exams, analytics, admin
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CBT Exam API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    db.init_db()
    seed.seed_admin()

# Public/auth routes
app.include_router(auth.router, prefix="/auth", tags=["auth"])

# User routes
app.include_router(users.router, prefix="/users", tags=["users"])

# Topics & exams
app.include_router(topics.router, prefix="/topics", tags=["topics"])
app.include_router(exams.router, prefix="/exams", tags=["exams"])

# Analytics & admin
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
