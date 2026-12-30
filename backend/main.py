
import os
import sqlite3
from datetime import datetime, timezone

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

APP_NAME = "KABINHLO"
VERSION = "0.2"

app = FastAPI(
    title=APP_NAME,
    version=VERSION,
    description="KABINHLO AI Core API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = os.getenv("KABINHLO_SECRET", "")

def connect_db():
    db = sqlite3.connect("kabinhlo.db")
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_message TEXT NOT NULL,
                bot_message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

init_db()

class ChatRequest(BaseModel):
    message: str
    mode: str = "auto"

def check_key(key):
    if API_KEY and key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

@app.get("/")
def home():
    return {
        "name": APP_NAME,
        "version": VERSION,
        "status": "running",
        "message": "Welcome to KABINHLO!"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(
    request: ChatRequest,
    x_api_key: str = Header(default="")
):
    check_key(x_api_key)

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    # AI model will be connected in a later version.
    reply = (
        "KABINHLO Core đã nhận tin nhắn: "
        + message
        + ". AI engine đang được phát triển."
    )

    with connect_db() as db:
        db.execute(
            """
            INSERT INTO messages
            (user_message, bot_message, created_at)
            VALUES (?, ?, ?)
            """,
            (
                message,
                reply,
                datetime.now(timezone.utc).isoformat()
            )
        )

    return {
        "engine": request.mode,
        "reply": reply,
        "version": VERSION
    }

@app.get("/history")
def history(x_api_key: str = Header(default="")):
    check_key(x_api_key)

    with connect_db() as db:
        rows = db.execute(
            "SELECT * FROM messages ORDER BY id DESC LIMIT 50"
        ).fetchall()

    return [dict(row) for row in rows]
