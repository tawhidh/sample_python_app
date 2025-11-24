from fastapi import FastAPI
from app.routers.student_router import router
from app.db import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student FastAPI App")

app.include_router(router)
