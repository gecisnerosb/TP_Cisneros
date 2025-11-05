import pandas as pd
import os

ventas_file = "venta.xlsx"
clientes_file = "cliente.xlsx"

try:

    if not os.path.exists(ventas_file) or not os.path.exists(clientes_file):
        raise FileNotFoundError("No se encontraron los archivos de datos")

    print("Se validaron que existen los archivos")  
except Exception as e:
    print(f"Error al leer el archivo: {e}")
