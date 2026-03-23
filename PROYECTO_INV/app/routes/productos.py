from fastapi import APIRouter
from app.services import inventario
from app.models.producto import ProductoCreate, ProductoUpdate
from app.core.exceptions import producto_no_encontrado

router = APIRouter()

@router.get("/")
def read_products(limit: int = 20, offset: int = 0):
    return inventario.get_all_products(limit, offset)

@router.get("/{product_id}")
def read_product(product_id: str):
    producto = inventario.get_product_by_id(product_id)
    if not producto:
        producto_no_encontrado()
    return producto

@router.post("/")
def create_product(producto: ProductoCreate):
    data = producto.model_dump(mode='json')
    return inventario.create_product(data)

@router.put("/{product_id}")
def update_product(product_id: str, producto: ProductoUpdate):
    data = producto.model_dump(mode='json')
    actualizado = inventario.update_product(product_id, data)
    if not actualizado:
        producto_no_encontrado()
    return actualizado

@router.delete("/{product_id}")
def delete_product(product_id: str):
    eliminado = inventario.delete_product(product_id)
    if not eliminado:
        producto_no_encontrado()
    return eliminado