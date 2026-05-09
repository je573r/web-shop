"""Gemini assistant integration for product questions."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Protocol

from catalog import get_product_catalog_summary


class AssistantClient(Protocol):
    """Define the interface used to talk to an LLM provider."""

    async def complete(self, system_prompt: str, user_prompt: str) -> str:
        """Return a single assistant response for the given prompts."""


@dataclass(slots=True)
class GeminiAssistant:
    """Gemini-backed assistant with a narrow product-support scope."""

    api_key: str
    model: str = "gemini-2.5-flash"
    max_output_tokens: int = 180

    async def complete(self, system_prompt: str, user_prompt: str) -> str:
        """Call Gemini and return the assistant text response."""

        def generate_response() -> str:
            """Run the Gemini request in a worker thread."""

            from google import generativeai as genai

            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(
                model_name=self.model,
            )
            full_prompt = f"{system_prompt}\n\nQuestion: {user_prompt}"
            response = model.generate_content(
                full_prompt,
                generation_config=genai.GenerationConfig(
                    max_output_tokens=self.max_output_tokens,
                ),
            )
            text = getattr(response, "text", "")
            return text.strip() or "The assistant could not generate a response."

        return await asyncio.to_thread(generate_response)


class DeterministicAssistant:
    """Fallback assistant used for local development and tests."""

    async def complete(self, system_prompt: str, user_prompt: str) -> str:
        """Produce a stable response without external API access."""

        del system_prompt
        catalog_summary = get_product_catalog_summary()
        return (
            "I can help with these products:\n"
            f"{catalog_summary}\n\n"
            f"You asked: {user_prompt}"
        )


def build_system_prompt() -> str:
    """Create the assistant instruction prompt."""

    return (
        "You are a concise, helpful web-shop assistant. "
        "Only answer using the provided catalog. "
        "If the catalog does not contain the answer, say that clearly and briefly. "
        f"Catalog:\n{get_product_catalog_summary()}"
    )
