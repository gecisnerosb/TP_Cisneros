import sqlalchemy
import pandas as pd

try:
    SQL_SERVER = {
    "driver": "ODBC Driver 17 for SQL Server",
    "server": "localhost", 
    "database": "BDAGENCY",
    "username": "sa",
    "password": "123456"
    }

    conn_str = f"mssql+pyodbc://{SQL_SERVER['username']}:{SQL_SERVER['password']}@" \
           f"{SQL_SERVER['server']}/{SQL_SERVER['database']}?" \
           f"driver={SQL_SERVER['driver'].replace(' ', '+')}"
    engine = sqlalchemy.create_engine(conn_str)

    clientes_file = "ventas_clientes.xlsx"
    ventas = pd.read_excel(clientes_file)

    ventas.to_sql("VentasClientes", con=engine, if_exists="replace", index=False)
    print("Datos cargados exitosamente en SQL Server.")
    
except Exception as e:
    print(f"Error al exportar los datos: {e}")