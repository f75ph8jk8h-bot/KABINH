from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Kabinh",
    description="Kabinh AI Platform",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "name": "Kabinh",
        "status": "online",
        "message": "Welcome to Kabinh AI!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "system": "Kabinh"
    }

@app.get("/about")
def about():
    return {
        "name": "Kabinh",
        "version": "0.1.0",
        "type": "AI Platform",
        "status": "in development"
    }
