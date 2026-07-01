from geopy.distance import geodesic

ciudades = {
    "Santiago": (-33.4489, -70.6693),
    "Valparaiso": (-33.0472, -71.6127),
    "Concepcion": (-36.8201, -73.0444),
    "Lima": (-12.0464, -77.0428),
    "Arequipa": (-16.4090, -71.5375),
    "Cusco": (-13.5319, -71.9675)
}

print("===================================")
print(" VIAJE ENTRE CHILE Y PERÚ ")
print(" Escriba 's' para salir")
print("===================================")

while True:

    origen = input("\nCiudad de Origen: ")

    if origen.lower() == "s":
        break

    destino = input("Ciudad de Destino: ")

    if destino.lower() == "s":
        break

    if origen not in ciudades or destino not in ciudades:
        print("\nCiudad no disponible.")
        continue

    print("\nMedios de transporte")
    print("1. Automóvil")
    print("2. Bus")
    print("3. Avión")

    opcion = input("Seleccione una opción: ")

    distancia_km = geodesic(ciudades[origen], ciudades[destino]).km
    distancia_millas = distancia_km * 0.621371

    if opcion == "1":
        medio = "Automóvil"
        velocidad = 80

    elif opcion == "2":
        medio = "Bus"
        velocidad = 70

    elif opcion == "3":
        medio = "Avión"
        velocidad = 800

    else:
        print("Opción inválida.")
        continue

    horas = distancia_km / velocidad

    print("\n========== RESULTADO ==========")
    print("Origen:", origen)
    print("Destino:", destino)
    print("Medio:", medio)
    print(f"Distancia: {distancia_km:.2f} km")
    print(f"Distancia: {distancia_millas:.2f} millas")
    print(f"Duración aproximada: {horas:.2f} horas")

    print("\nNarrativa del viaje")
    print(f"El viaje desde {origen} hasta {destino} se realizará en {medio}.")
    print(f"Se recorrerán aproximadamente {distancia_km:.2f} kilómetros.")
    print(f"El tiempo estimado de viaje es de {horas:.2f} horas.")
