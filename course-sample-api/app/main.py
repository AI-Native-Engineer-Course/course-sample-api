"""course-sample-api — minimal FastAPI service used as the demo target
for the AI-Native Engineer course CI/CD lectures (Module 4 Lesson 4).

Intentionally small. The point of this app is to give the pipeline
something real to lint, test, build, scan, and deploy — not to be
a realistic product.
"""
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Course Sample API",
    description="Demo target for AI-Native Engineer Module 4 CI/CD lessons.",
    version="0.1.0",
)


class Product(BaseModel):
    id: int
    name: str
    price: float


# In-memory data so the pipeline doesn't need a database.
_PRODUCTS: List[Product] = [
    Product(id=1, name="Widget", price=9.99),
    Product(id=2, name="Gadget", price=19.99),
    Product(id=3, name="Sprocket", price=4.50),
]


@app.get("/health")
def health() -> dict:
    """Liveness probe used by the deploy pipeline."""
    return {"status": "ok"}


@app.get("/products", response_model=List[Product])
def list_products() -> List[Product]:
    """Return all products."""
    return _PRODUCTS


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int) -> Product:
    """Return a single product by id, or 404 if not found."""
    for p in _PRODUCTS:
        if p.id == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")
