"""Unit tests for the web shop application."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from ai_assistant import DeterministicAssistant, build_system_prompt
from app import create_app
from catalog import list_products
from routes import router


@pytest.mark.asyncio
async def test_deterministic_assistant_returns_catalog_summary() -> None:
    """The fallback assistant should respond without external API access."""

    assistant = DeterministicAssistant()
    response = await assistant.complete("system", "Which product is best?")
    assert "Minimal Desk Lamp" in response
    assert "Which product is best?" in response


def test_catalog_returns_expected_products() -> None:
    """The catalog should expose a stable list of products."""

    products = list_products()
    assert len(products) >= 3
    # original items remain available for backward compatibility
    names = [p.name for p in products]
    assert "Minimal Desk Lamp" in names


def test_system_prompt_mentions_catalog() -> None:
    """The assistant prompt should constrain answers to the catalog."""

    prompt = build_system_prompt()
    assert "Only answer using the provided catalog" in prompt
    assert "Ceramic Coffee Mug" in prompt


def test_chat_route_uses_configured_assistant() -> None:
    """The chat route should return the configured assistant response."""

    app = FastAPI()
    app.include_router(router)
    app.state.assistant = SimpleNamespace(
        complete=lambda system_prompt, user_prompt: _fake_complete(
            system_prompt, user_prompt
        )
    )

    with TestClient(app) as client:
        response = client.post("/api/chat", json={"message": "Tell me about mugs"})

    assert response.status_code == 200
    assert response.json()["reply"] == "mock reply"


def test_chat_route_falls_back_when_primary_assistant_fails() -> None:
    """The chat route should gracefully fall back if the primary provider errors."""

    app = FastAPI()
    app.include_router(router)
    app.state.assistant = SimpleNamespace(complete=_failing_complete)

    with TestClient(app) as client:
        response = client.post("/api/chat", json={"message": "Tell me about mugs"})

    assert response.status_code == 200
    reply = response.json()["reply"]
    assert "I can help with these products" in reply
    assert "You asked: Tell me about mugs" in reply


async def _fake_complete(system_prompt: str, user_prompt: str) -> str:
    """Return a stable test double response."""

    assert "catalog" in system_prompt.lower()
    assert user_prompt == "Tell me about mugs"
    return "mock reply"


async def _failing_complete(system_prompt: str, user_prompt: str) -> str:
    """Raise an error to simulate a provider failure."""

    del system_prompt, user_prompt
    raise RuntimeError("provider unavailable")


def test_create_app_uses_deterministic_assistant_when_key_missing() -> None:
    """The app should fall back cleanly when no API key is configured."""
    # Ensure environment keys are not present for the duration of this test
    import os

    saved_g = os.environ.pop("GEMINI_API_KEY", None)
    saved_google = os.environ.pop("GOOGLE_API_KEY", None)
    try:
        app = create_app()
        assert isinstance(app.state.assistant, DeterministicAssistant)
    finally:
        if saved_g is not None:
            os.environ["GEMINI_API_KEY"] = saved_g
        if saved_google is not None:
            os.environ["GOOGLE_API_KEY"] = saved_google



