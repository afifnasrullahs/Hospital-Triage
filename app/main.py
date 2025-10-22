from sys import version
from turtle import title
from fastapi import FastAPI 
from app.routers import recommend

app = FastAPI(
    title="hospital Triage System",
    description="suggests hospital department based on patient symptoms using LLM Gemini",
    version="1.0.0"
)

app.include_router(recommend.router)