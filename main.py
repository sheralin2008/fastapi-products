import json
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response, status

from models import Manufacturer, ProductCreate, ProductUpdate


app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
PRODUCTS_FILE = BASE_DIR / "products.json"


def load_products():
    with PRODUCTS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_products(products):
    with PRODUCTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            products,
            file,
            ensure_ascii=False,
            indent=4
        )


@app.get("/")
def home():
    return {"message": "Сервер работает"}


@app.get("/products")
def get_products():
    return load_products()


@app.get("/products/search")
def search_products(q: str):
    products = load_products()
    result = []
    for product in products:
        if q.lower() in product["product_name"].lower():
            result.append(product)
    return result


@app.get("/products/{id}")
def get_productsID(id: int):
    products = load_products()

    for product in products:
        if product["id"] == id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Товар не найден"
    )


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    products = load_products()

    new_id = max(
        (item["id"] for item in products),
        default=0
    ) + 1

    new_product = {
        "id": new_id,
        **product.model_dump()
    }

    products.append(new_product)
    save_products(products)
    return new_product


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductCreate):
    products = load_products()

    for index, item in enumerate(products):
        if item["id"] == product_id:
            new_product = {
                "id": product_id,
                **product.model_dump()
            }
            products[index] = new_product
            save_products(products)
            return new_product

    raise HTTPException(
        status_code=404,
        detail="Товар не найден"
    )


@app.patch("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    products = load_products()
    update_data = product.model_dump(exclude_unset=True)

    for index, item in enumerate(products):
        if item["id"] == product_id:
            updated_item = {**item, **update_data}
            products[index] = updated_item
            save_products(products)
            return updated_item

    raise HTTPException(
        status_code=404,
        detail="Товар не найден"
    )


@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    products = load_products()

    for index, item in enumerate(products):
        if item["id"] == product_id:
            products.pop(index)
            save_products(products)
            return Response(
                status_code=status.HTTP_204_NO_CONTENT
            )

    raise HTTPException(
        status_code=404,
        detail="Товар не найден"
    )