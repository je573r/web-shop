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
    assert len(products) == 3
    assert products[0].name == "Minimal Desk Lamp"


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


async def _fake_complete(system_prompt: str, user_prompt: str) -> str:
    """Return a stable test double response."""

    assert "catalog" in system_prompt.lower()
    assert user_prompt == "Tell me about mugs"
    return "mock reply"


def test_create_app_uses_deterministic_assistant_when_key_missing() -> None:
    """The app should fall back cleanly when no API key is configured."""

    app = create_app()
    assert isinstance(app.state.assistant, DeterministicAssistant)



