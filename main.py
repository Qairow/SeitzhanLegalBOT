import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_CHAT_ID = os.getenv("OWNER_CHAT_ID")


class Lead(BaseModel):
    name: str
    phone: str
    message: str | None = None


@app.get("/")
def home():
    return {"status": "Backend is running"}


@app.post("/api/lead")
def send_lead(lead: Lead):
    text = f"""
📩 Новая заявка с сайта

👤 Имя: {lead.name}
📞 Телефон: {lead.phone}
💬 Сообщение: {lead.message or "Не указано"}
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(url, json={
        "chat_id": OWNER_CHAT_ID,
        "text": text
    })

    if response.status_code != 200:
        return {"success": False, "error": response.text}

    return {"success": True}