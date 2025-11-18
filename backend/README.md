# Backend (FastAPI) for CBT

## Run locally
- Create a Python virtualenv
- Install requirements: pip install -r requirements.txt
- Set DATABASE_URL in .env (default uses Postgres in docker-compose)
- Run: uvicorn app.main:app --reload --port 8000

Default admin user: admin@cbt.com / admin123
