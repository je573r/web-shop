"""API routes for the web shop and AI assistant."""

from __future__ import annotations

import logging
from dataclasses import asdict
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from starlette.templating import Jinja2Templates

from ai_assistant import AssistantClient, DeterministicAssistant, build_system_prompt
from catalog import list_products


router = APIRouter()
templates = Jinja2Templates(directory="templates")
logger = logging.getLogger(__name__)


class AssistantRequest(BaseModel):
    """Payload for chat requests."""

    message: str = Field(min_length=1, max_length=500)


class AssistantResponse(BaseModel):
    """Structured assistant reply payload."""

    reply: str
    status: Literal["ok", "error"] = "ok"


class ProductResponse(BaseModel):
    """API representation of a catalog item."""

    id: int
    name: str
    price: str
    description: str


def get_assistant(request: Request) -> AssistantClient:
    """Return the configured assistant implementation."""

    assistant = getattr(request.app.state, "assistant", None)
    if assistant is None:
        raise RuntimeError("Assistant client is not configured")
    return assistant


@router.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    """Render the storefront landing page."""

    products = [asdict(product) for product in list_products()]
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"products": products},
    )


@router.get("/products", response_model=list[ProductResponse])
async def products() -> list[ProductResponse]:
    """Return all products in the catalog."""

    return [
        ProductResponse(
            id=product.id,
            name=product.name,
            price=str(product.price),
            description=product.description,
        )
        for product in list_products()
    ]


@router.get("/api/products", response_model=list[ProductResponse])
async def api_products() -> list[ProductResponse]:
    """Return all products for API clients."""

    return await products()


@router.post("/api/chat", response_model=AssistantResponse)
async def chat(
    payload: AssistantRequest,
    assistant: Annotated[AssistantClient, Depends(get_assistant)],
) -> AssistantResponse:
    """Answer a customer question about the catalog."""

    system_prompt = build_system_prompt()
    try:
        reply = await assistant.complete(system_prompt, payload.message)
    except Exception as exc:  # pragma: no cover - defensive boundary
        logger.exception("Primary assistant failed; switching to deterministic fallback")
        try:
            reply = await DeterministicAssistant().complete(system_prompt, payload.message)
        except Exception as fallback_exc:  # pragma: no cover - defensive boundary
            raise HTTPException(status_code=502, detail="Assistant unavailable") from fallback_exc
    return AssistantResponse(reply=reply)


@router.post("/api/assistant", response_model=AssistantResponse)
async def assistant_alias(
    payload: AssistantRequest,
    assistant: Annotated[AssistantClient, Depends(get_assistant)],
) -> AssistantResponse:
    """Alias for the assistant chat endpoint."""

    return await chat(payload, assistant)
