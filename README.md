# Full CBT Project (FastAPI + React)

This repository contains a starter full CBT (Computer Based Test) system with:

- FastAPI backend (Postgres, JWT auth)
- React frontend (Vite)
- Dockerfiles for backend & frontend
- docker-compose.yml for local development
- render.yaml for Render.com blueprint deploy
- GitHub Actions workflow skeleton for auto-deploy (requires Render deploy hooks in secrets)

## Quick local run (requires Docker):
1. docker-compose up --build
2. Backend: http://localhost:8000
3. Frontend: http://localhost:5173

Default admin: admin@cbt.com / admin123

Notes:
- Change SECRET_KEY in backend/.env before production.
- This is a starter project. Improve security, add migrations (Alembic), and harden before public use.
