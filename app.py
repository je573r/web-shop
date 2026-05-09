"""Application entry point for the web shop."""

from __future__ import annotations

import os

from dotenv import load_dotenv
from fastapi import FastAPI

from ai_assistant import DeterministicAssistant, GeminiAssistant
from routes import router


load_dotenv()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    app = FastAPI(title="Minimalist Python Web-Shop")
    app.include_router(router)

    gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if gemini_api_key:
        app.state.assistant = GeminiAssistant(api_key=gemini_api_key)
    else:
        app.state.assistant = DeterministicAssistant()

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
