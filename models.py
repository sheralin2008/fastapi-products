from pydantic import BaseModel


class Manufacturer(BaseModel):
    name: str
    country: str


class ProductCreate(BaseModel):
    product_name: str
    category: str
    price: int
    in_stock: bool
    description: str | None = None
    tags: list[str]
    details: dict | None = None
    supplier: str | None = None
    manufacturer: Manufacturer


class ProductUpdate(BaseModel):
    product_name: str | None = None
    category: str | None = None
    price: int | None = None
    in_stock: bool | None = None
    description: str | None = None
    tags: list[str] | None = None
    details: dict | None = None
    supplier: str | None = None
    manufacturer: Manufacturer | None = None