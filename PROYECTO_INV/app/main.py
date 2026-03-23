from fastapi import FastAPI
from app.routes import productos

app = FastAPI(title="Proyecto Inventario API")

app.include_router(productos.router, prefix="/products", tags=["Productos"])