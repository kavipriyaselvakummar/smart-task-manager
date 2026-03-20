from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine
import models
from routes import auth_routes, task_routes

# Create all database tables based on your models.
# This is safe to call every time — it skips tables that already exist.
models.Base.metadata.create_all(bind=engine)

# Create the FastAPI application
app = FastAPI(
    title="Smart Task Manager API",
    description="Backend for the Smart Task Manager app",
    version="1.0.0"
)

# ─── CORS MIDDLEWARE ──────────────────────────────────────────────────────────
# CORS lets your frontend (running on port 3000) talk to this backend
# (running on port 8000). Without this, the browser blocks the requests.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000", "http://127.0.0.1:8000"],  # your Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],    # allow GET, POST, PUT, DELETE, PATCH
    allow_headers=["*"],    # allow Authorization header (for JWT)
)

# ─── REGISTER ROUTES ─────────────────────────────────────────────────────────
# Attach our route files. The prefix in each router is combined here:
# auth_routes → /auth/register, /auth/login
# task_routes → /tasks/, /tasks/{id}, etc.
app.include_router(auth_routes.router)
app.include_router(task_routes.router)


# A simple health check endpoint — useful to confirm the server is running
@app.get("/")
def root():
    return {"message": "Smart Task Manager API is running"}