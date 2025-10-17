import requests
import urllib.parse

# URL base y clave de API para Graphhopper
route_url = "https://graphhopper.com/api/1/route?"
# NOTA: Reemplaza esta clave con la tuya si deja de funcionar.
key = "5154a17b-7c93-4773-889e-f4a6bb250bc3" 

def geocoding(location, key):
    """
    Esta función toma una ubicación y una clave de API, y devuelve el estado, 
    latitud, longitud y el nombre formateado de la ubicación.
    """
    geocode_url = "https://graphhopper.com/api/1/geocode?"
    
    # Bucle para asegurar que el usuario ingrese una ubicación no vacía
    while not location.strip():
        location = input("Por favor, ingrese una ubicación válida: ")

    url = geocode_url + urllib.parse.urlencode({"q": location, "limit": "1", "key": key})

    try:
        replydata = requests.get(url)
        replydata.raise_for_status() # Lanza un error para códigos 4xx/5xx
        json_data = replydata.json()
        json_status = replydata.status_code

        if json_status == 200 and json_data.get("hits"):
            hit = json_data["hits"][0]
            lat = hit["point"]["lat"]
            lng = hit["point"]["lng"]
            name = hit.get("name", "")
            value = hit.get("osm_value", "")
            country = hit.get("country", "")
            state = hit.get("state", "")

            # Formatea el nombre completo de la ubicación para mostrarlo
            if state and country:
                new_loc = f"{name}, {state}, {country}"
            elif country:
                new_loc = f"{name}, {country}"
            else:
                new_loc = name
            
            print(f"URL de Geocodificación para {new_loc} (Tipo: {value}):\n{url}")
            return json_status, lat, lng, new_loc
        else:
            # Maneja el caso en que la API responde OK, pero no encuentra la ubicación
            print(f"No se encontraron resultados para la ubicación: '{location}'")
            return json_status, None, None, location

    except requests.exceptions.RequestException as e:
        print(f"Error de conexión o en la solicitud de geocodificación: {e}")
        return None, None, None, location
    except (KeyError, IndexError) as e:
        print(f"Error al procesar la respuesta JSON de geocodificación: {e}")
        return None, None, None, location

# Bucle principal del programa
while True:
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("  Perfiles de vehículo disponibles:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("  car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    
    profile = ["car", "bike", "foot"]
    vehicle = input("Ingrese un perfil de vehículo (o 's'/'salir' para terminar): ")
    
    if vehicle.lower() in ["quit", "q", "s", "salir"]:
        print("Saliendo del programa...")
        break
    elif vehicle.lower() not in profile:
        vehicle = "car"
        print("No se ingresó un perfil válido. Usando 'car' por defecto.")
    else:
        vehicle = vehicle.lower()

    loc1 = input("Lugar de Origen: ")
    if loc1.lower() in ["quit", "q", "s", "salir"]:
        print("Saliendo del programa...")
        break
    orig = geocoding(loc1, key)

    loc2 = input("Lugar de Destino: ")
    if loc2.lower() in ["quit", "q", "s", "salir"]:
        print("Saliendo del programa...")
        break
    dest = geocoding(loc2, key)

    print("=================================================")
    # Comprueba que ambas ubicaciones se hayan geocodificado correctamente
    if orig and dest and orig[0] == 200 and dest[0] == 200:
        op = f"&point={orig[1]}%2C{orig[2]}"
        dp = f"&point={dest[1]}%2C{dest[2]}"
        
        # Se agrega locale="es" para obtener instrucciones en español
        paths_url = route_url + urllib.parse.urlencode({"key": key, "vehicle": vehicle, "locale": "es"}) + op + dp
        
        try:
            paths_response = requests.get(paths_url)
            paths_response.raise_for_status()
            paths_data = paths_response.json()

            print(f"URL de la API de Enrutamiento:\n{paths_url}")
            print("=================================================")
            print(f"Resumen del Viaje de '{orig[3]}' a '{dest[3]}' en '{vehicle}'")
            print("=================================================")

            if paths_data.get("paths"):
                path_info = paths_data["paths"][0]
                distancia_km = path_info["distance"] / 1000
                tiempo_ms = path_info["time"]

                # Formatear tiempo a HH:MM:SS
                segundos_totales = tiempo_ms // 1000
                horas = segundos_totales // 3600
                minutos = (segundos_totales % 3600) // 60
                segundos = segundos_totales % 60
                
                print(f"Distancia Total: {distancia_km:.2f} km")
                print(f"Duración del Viaje: {horas:02d}:{minutos:02d}:{segundos:02d}")
                print("-------------------------------------------------")
                print("Instrucciones del viaje:")
                
                for instruccion in path_info["instructions"]:
                    dist_inst_km = instruccion['distance'] / 1000
                    print(f"- {instruccion['text']} ({dist_inst_km:.2f} km)")
            else:
                print(f"No se pudo encontrar una ruta. Mensaje de la API: {paths_data.get('message', 'Error desconocido')}")

        except requests.exceptions.RequestException as e:
            print(f"Error de conexión o en la solicitud de ruta: {e}")
        except (KeyError, IndexError) as e:
            print(f"Error al procesar la respuesta de la ruta: {e}")
            
    else:
        print("No se pudo obtener la ruta porque una o ambas ubicaciones no son válidas.")
