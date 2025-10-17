Este proyecto consiste en un script de Python que funciona como un software de geolocalización. La aplicación interactúa con la API de Graphhopper Directions para proporcionar rutas optimizadas entre dos puntos geográficos.



El usuario puede ingresar un lugar de origen y un destino, y el programa devolverá:

La distancia total del viaje en kilómetros y millas.

La duración estimada del trayecto en formato HH:MM:SS.

Las instrucciones detalladas paso a paso para completar la ruta.


El script está diseñado para ejecutarse en la consola y ha sido mejorado para que toda la interacción con el usuario sea en español.


🚀 Cómo Ejecutar el Script
Para ejecutar este programa, sigue los siguientes pasos.

Requisitos Previos
Tener Python 3 instalado en tu sistema.

Una clave (API Key) válida del servicio Graphhopper. Debes registrarte en su sitio para obtener una.


Pasos de Ejecución
Clona o descarga este repositorio. Puedes usar el siguiente comando en tu terminal:

Bash

git clone [https://github.com/vicomigual-web/Evaluacion2]
Instala las dependencias. Este script requiere la librería requests para realizar las llamadas a la API. Instálala usando pip:



pip install requests
Configura tu API Key. Abre el archivo de Python (.py) en un editor de texto o IDE y reemplaza el valor de la variable key con tu propia clave de API de Graphhopper.

Ejecuta el script. Navega hasta la carpeta del proyecto en tu terminal y ejecuta el siguiente comando:

Bash

python3 graphhopper.py
Nota: En algunos sistemas, el comando puede ser python en lugar de python3.

Interactúa con el programa. La consola te pedirá que ingreses un perfil de vehículo, un lugar de origen y un destino. Para salir del programa, puedes escribir "s" o "salir" en cualquiera de las solicitudes de entrada.
