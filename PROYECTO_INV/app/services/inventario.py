from app.core.db import supabase

def get_all_products(limit: int = 20, offset: int = 0):
    response = supabase.table("products").select("*").range(offset, offset + limit - 1).execute()
    return response.data

def get_product_by_id(product_id: str):
    response = supabase.table("products").select("*").eq("id", product_id).execute()
    return response.data[0] if response.data else None

def create_product(data: dict):
    response = supabase.table("products").insert(data).execute()
    return response.data[0] if response.data else None

def update_product(product_id: str, data: dict):
    response = supabase.table("products").update(data).eq("id", product_id).execute()
    return response.data[0] if response.data else None

def delete_product(product_id: str):
    response = supabase.table("products").delete().eq("id", product_id).execute()
    return response.data[0] if response.data else None