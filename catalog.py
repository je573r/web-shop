"""Product catalog data and helpers for the web shop."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class Product:
    """Represent a single product in the shop catalog."""

    id: int
    name: str
    price: Decimal
    description: str


_PRODUCTS = [
    Product(
        id=1,
        name="Minimal Desk Lamp",
        price=Decimal("29.99"),
        description="Warm, adjustable lighting for focused workspaces.",
    ),
    Product(
        id=2,
        name="Ceramic Coffee Mug",
        price=Decimal("14.50"),
        description="A balanced, durable mug for daily use.",
    ),
    Product(
        id=3,
        name="Canvas Tote",
        price=Decimal("18.00"),
        description="A simple carry-all for errands and everyday essentials.",
    ),
]


def list_products() -> list[Product]:
    """Return the full catalog ordered for display."""

    return list(_PRODUCTS)


def get_product_catalog_summary() -> str:
    """Return a compact natural-language summary of the catalog."""

    lines = []
    for product in _PRODUCTS:
        lines.append(
            f"- {product.name}: ${product.price} - {product.description}"
        )
    return "\n".join(lines)
