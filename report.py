import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:  
    clientes_file = "ventas_clientes.xlsx"
    dataset = pd.read_excel(clientes_file)

    # Estadísticas descriptivas
    resumen = dataset.describe(include="all")
    resumen.to_excel("reportes.xlsx")

    # Ventas por Tipo de Ruta
    ventas_tipo_ruta = dataset.groupby("DomInt")["TotalCost"].sum().reset_index()
    plt.pie(ventas_tipo_ruta["TotalCost"], labels=ventas_tipo_ruta["DomInt"],autopct="%1.1f%%", startangle=90)
    plt.title("Ventas por Tipo de Ruta")
    plt.savefig("ventas_por_tipo_de_ruta.png")
    plt.close()

     # Cantidad de Ventas por Destino
    plt.figure(figsize=(6,4))
    ventas_destino = dataset.groupby("Destination")["Destination"].count()
    sns.barplot(x=ventas_destino.index, y=ventas_destino.values)
    plt.title("Cantidad de Ventas por Destino")
    plt.ylabel("Ventas")
    plt.xlabel("Destinos")
    plt.savefig("cantidad_de_ventas_por_destino.png")
    plt.close()

# Ventas por Globalizador
    plt.figure(figsize=(6,4))
    ventas_globalizador = dataset.groupby("ResSystem")["TotalCost"].sum().reset_index()
    plt.pie(ventas_globalizador["TotalCost"], labels=ventas_globalizador["ResSystem"],autopct="%1.1f%%", startangle=90)
    plt.title("Participacion por Globalizador")    
    plt.savefig("ventas_por_globalizador.png")
    plt.close()
    
 # Ventas por Servicio Especifico
    plt.figure(figsize=(17, 6), dpi=80)
    ventas_itinerary = dataset.groupby("Itinerary")["TotalCost"].sum().reset_index()
    plt.barh(ventas_itinerary["Itinerary"], ventas_itinerary["TotalCost"],color="lightcoral")
    plt.title("Ventas por Servicio Especifico")
    plt.xlabel("Ventas")
    plt.ylabel("Servicio")
    plt.savefig("ventas_por_servicio.png")
    plt.close()

   # Forma de Pago en Ventas por Tipo de Servicio
    ventas_travelType = dataset.groupby("TravelType")["InvoiceNumber"].count().reset_index()
    conditionC = dataset["Fop"] == "C"
    conditionP = dataset["Fop"] == "P"
    ventas_cash = dataset.where(conditionC).groupby("TravelType")["TotalCost"].sum().reset_index()
    ventas_plastic = dataset.where(conditionP).groupby("TravelType")["TotalCost"].sum().reset_index()
    fig, ax = plt.subplots()
    ax.bar(ventas_travelType["TravelType"], ventas_cash["TotalCost"], label="Cash")
    ax.bar(ventas_travelType["TravelType"], ventas_plastic["TotalCost"], bottom = ventas_cash["TotalCost"], label="Plastic")    
    plt.title("Ventas por Forma de Pago")
    plt.ylabel("Ventas")
    plt.xlabel("Tipo de Servicio")
    plt.legend()
    plt.savefig("forma_de_pago_por_tipo_de_servicio.png")
    plt.close()

    print("Se crearon los reportes") 
except Exception as e:
    print(f"Error al generar los reportes: {e}")