import pandas as pd

ventas_file = 'ventas.xlsx'
clientes_file = 'clientes.xlsx'

try:

    ventas = pd.read_excel(ventas_file)
    clientes = pd.read_excel(clientes_file) 
    
    # Eliminar duplicados
    ventas = ventas.drop_duplicates()
    clientes = clientes.drop_duplicates()

    # Rellenar valores nulos
    clientes["City"] = clientes["City"].fillna("Sin_Ciudad")
    clientes["EMail"] = clientes["EMail"].fillna("sin_email@costamar.com")
    clientes["Phone"] = clientes["Phone"].fillna("Sin_Telefono")
    ventas["TicketNum"] = ventas["TicketNum"].fillna("Sin_Ticket")

    # Crear columnas de calculos
    ventas["TotalCost"] = ventas["BaseFare"] + ventas["Taxes"] + ventas["Discount"]
    ventas["CommAmount"] = ventas["BaseFare"] * ventas["CommPercent"] / 100

    # Unir datos de clientes con ventas
    dataset = pd.merge(ventas, clientes, on="AccountId", how="left")

    # Ordenar columnas
    dataset = dataset[
        ["InvoiceNumber", "AccountId", "Name", "Addr1", "Addr2", "Addr3", "City", "EMail", "Phone", "DateOpen", 
         "InvoiceDate", "TravelType", "Traveler", "BkAgt", "DepartDate", "ReturnDate", "BaseFare", "Taxes", 
         "Discount", "TotalCost", "CommPercent", "CommAmount", "Fop", "DomInt", "Destination", "Airline",
         "TicketNum", "Itinerary", "Status", "ResSystem"]
    ]

    #Solo ventas con Status Open
    dataset = dataset[dataset["Status"].str.startswith("O", na=False)]
    dataset = dataset.dropna(axis=1, how="all")

    # Exportar a Excel
    archivo_excel = "ventas_clientes.xlsx"
    dataset.to_excel(archivo_excel, index=False)

    print("Se realizo la limpieza de datos y consolidacion") 
except Exception as e:
    print(f"Error al transformar los datos: {e}")