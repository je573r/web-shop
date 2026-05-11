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
    Product(id=1, name="Minimal Desk Lamp", price=Decimal("29.99"), description="Warm, adjustable lighting for focused workspaces."),
    Product(id=2, name="Ceramic Coffee Mug", price=Decimal("14.50"), description="A balanced, durable mug for daily use."),
    Product(id=3, name="Canvas Tote", price=Decimal("18.00"), description="A simple carry-all for errands and everyday essentials."),
    Product(id=4, name="Everyday Notebook", price=Decimal("9.95"), description="Lay-flat pages and a soft-touch cover for notes and sketches."),
    Product(id=5, name="Slim Ballpoint Pen", price=Decimal("3.50"), description="Smooth ink with a balanced metal barrel."),
    Product(id=6, name="Bamboo Cutting Board", price=Decimal("24.00"), description="Durable, naturally antimicrobial surface for everyday cooking."),
    Product(id=7, name="Insulated Water Bottle", price=Decimal("22.00"), description="Keeps drinks cold for 24 hours and hot for 12 hours."),
    Product(id=8, name="Wireless Charging Pad", price=Decimal("34.99"), description="Sleek pad compatible with Qi-enabled devices."),
    Product(id=9, name="USB-C Desk Hub", price=Decimal("49.00"), description="Compact hub with HDMI, Ethernet, and multiple USB ports."),
    Product(id=10, name="Travel Adapter Kit", price=Decimal("19.99"), description="Universal adapters for international travel."),
    Product(id=11, name="Everyday Wireless Headphones", price=Decimal("89.99"), description="Comfortable on-ear design with clear audio and long battery life."),
    Product(id=12, name="Compact Umbrella", price=Decimal("16.00"), description="Wind-resistant frame with compact folding design."),
    Product(id=13, name="Ceramic Planter", price=Decimal("27.50"), description="Small planter with drainage for houseplants."),
    Product(id=14, name="Wool Throw Blanket", price=Decimal("69.00"), description="Cozy, breathable wool perfect for chilly evenings."),
    Product(id=15, name="Reusable Food Wraps", price=Decimal("12.00"), description="Eco-friendly beeswax wraps for food storage."),
    Product(id=16, name="Minimal Wall Clock", price=Decimal("39.00"), description="Quiet sweep movement and understated design."),
    Product(id=17, name="Natural Soap Set", price=Decimal("15.00"), description="Three-scent set made from gentle, plant-based ingredients."),
    Product(id=18, name="Adjustable Laptop Stand", price=Decimal("44.99"), description="Aluminum stand that improves posture and cooling."),
    Product(id=19, name="LED Desk Strip Light", price=Decimal("21.00"), description="Subtle under-shelf lighting with warm tone."),
    Product(id=20, name="Smart Plug", price=Decimal("18.99"), description="WiFi-enabled plug with scheduling and energy monitoring."),
    Product(id=21, name="Slip-on House Slippers", price=Decimal("24.50"), description="Lightweight, machine-washable comfort for home."),
    Product(id=22, name="Organic Cotton Tee", price=Decimal("28.00"), description="Breathable, durable tee cut for everyday wear."),
    Product(id=23, name="Minimal Backpack", price=Decimal("79.00"), description="Water-resistant fabric with laptop compartment."),
    Product(id=24, name="Portable Coffee Grinder", price=Decimal("39.50"), description="Manual grinder for fresh coffee anywhere."),
    Product(id=25, name="Desk Plant Care Kit", price=Decimal("12.99"), description="Mini tools and fertilizer for small indoor plants."),
    Product(id=26, name="Noise-Reducing Earbuds", price=Decimal("59.99"), description="In-ear fit with passive noise reduction."),
    Product(id=27, name="Ceramic Serving Bowl", price=Decimal("32.00"), description="Hand-glazed finish for everyday meals."),
    Product(id=28, name="Scented Candle - Linen", price=Decimal("22.00"), description="Clean linen scent with cotton wick for even burn."),
    Product(id=29, name="Minimal Key Organizer", price=Decimal("17.50"), description="Keeps keys quiet and compact in your pocket."),
    Product(id=30, name="Portable Bluetooth Speaker", price=Decimal("49.99"), description="Clear sound in a small, durable package."),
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
