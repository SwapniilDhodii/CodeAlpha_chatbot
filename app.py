from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from chatbot import FAQChatbot

BASE_DIR = Path(__file__).parent
UI_PATH = BASE_DIR / "static" / "index.html"

app = FastAPI(title="TechStore FAQ Chatbot")
bot = FAQChatbot()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def serve_chat_ui() -> FileResponse:
    """Serve the single-page chat UI."""
    return FileResponse(UI_PATH)


@app.get("/faqs")
def list_faqs() -> dict:
    """Return FAQ questions for quick starter suggestions."""
    return {"questions": [item["question"] for item in bot.faqs]}


@app.post("/chat")
def chat(request: ChatRequest) -> dict:
    """Match a user question to the best FAQ answer."""
    return bot.get_response(request.message)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
