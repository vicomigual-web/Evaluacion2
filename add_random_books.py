
import requests
import random
import string

# URL base y credenciales
BASE_URL = "http://library.demo.local/api/v1"

print("Obteniendo token de autenticación...")
try:
    # 1. Obtener el token de autenticación
    auth_response = requests.post(f"{BASE_URL}/loginViaBasic", auth=('cisco', 'Cisco123!'))
    auth_response.raise_for_status()  # Lanza un error si la solicitud falla
    token = auth_response.json().get('token')
    headers = {'X-API-KEY': token}
    print("Token obtenido exitosamente.")

    # 2. Bucle para agregar 50 libros
    print("\nAgregando 50 libros aleatorios...")
    for i in range(8, 58): # Comenzamos desde el id 8
        book_data = {
            "id": i,
            "title": "Libro " + ''.join(random.choices(string.ascii_uppercase + string.digits, k=10)),
            "author": "Autor_" + ''.join(random.choices(string.ascii_uppercase, k=5)),
            "isbn": ''.join(random.choices(string.digits, k=13))
        }
        
        add_response = requests.post(f"{BASE_URL}/books", headers=headers, json=book_data)
        
        if add_response.status_code == 200:
            print(f"Libro con ID {i} agregado correctamente.")
        else:
            print(f"Error al agregar libro ID {i}: {add_response.status_code} - {add_response.text}")

    # 3. Listar todos los libros para verificar (manejando paginación y pidiendo el ISBN)
    print("\n--- Listado final de todos los libros ---")
    
    all_books = []
    page_number = 1
    
    while True:
        # ----> LÍNEA CORREGIDA <----
        # Agregamos 'includeISBN': 'true' a los parámetros de la solicitud
        params = {'page': page_number, 'includeISBN': 'true'}
        response = requests.get(f"{BASE_URL}/books", headers=headers, params=params)
        
        if response.status_code == 200:
            books_on_page = response.json()
            
            if not books_on_page:
                break
            
            all_books.extend(books_on_page)
            page_number += 1
        else:
            print(f"Error al obtener la página {page_number}. Código: {response.status_code}")
            break
            
    # Imprimimos la lista completa
    print(all_books)
    print(f"\nTotal de libros encontrados: {len(all_books)}")

except requests.exceptions.RequestException as e:
    print(f"Error de conexión: {e}")