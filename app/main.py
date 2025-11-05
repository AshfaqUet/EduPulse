from fastapi import FastAPI
from app.api.routes import auth, homework, attendence

app = FastAPI(title="EduPulse API", docs_url="/docs")

app.include_router(auth.router, tags=["auth"])
app.include_router(homework.router, tags=["homework"])
app.include_router(attendence.router, tags=["attendance"])