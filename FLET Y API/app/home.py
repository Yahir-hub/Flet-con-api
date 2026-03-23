import flet as ft
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.transacciones_api_productos import list_products

def main(page: ft.Page):
    page.title = "Sistema de Inventario"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    
    titulo = ft.Text("Lista de Productos desde FastAPI", size=24, weight=ft.FontWeight.BOLD)
    
    lista_productos = ft.ListView(expand=True, spacing=10)

    def cargar_datos(e=None):
        lista_productos.controls.clear()
        try:
            productos = list_products()
            
            if isinstance(productos, list):
                if not productos:
                    lista_productos.controls.append(ft.Text("No hay productos en la base de datos."))
                for prod in productos:
                    lista_productos.controls.append(
                        ft.Card(
                            content=ft.Container(
                                padding=10,
                                content=ft.Text(f"Datos del producto: {prod}")
                            )
                        )
                    )
            else:
                lista_productos.controls.append(ft.Text(f"Respuesta de la API: {productos}"))
                
        except Exception as ex:
            lista_productos.controls.append(
                ft.Text(f"Error de conexión: {ex}", color=ft.colors.RED)
            )
        page.update()

    btn_cargar = ft.ElevatedButton(
        text="Obtener Productos",
        icon=ft.icons.DOWNLOAD,
        on_click=cargar_datos
    )

    page.add(titulo, btn_cargar, lista_productos)
    
    cargar_datos()

if __name__ == "__main__":
    ft.app(target=main)