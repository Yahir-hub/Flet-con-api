from fastapi import HTTPException

def producto_no_encontrado():
    raise HTTPException(status_code=404, detail="Producto no encontrado en la base de datos")