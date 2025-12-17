# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 3: Hacer una petición GET a https://httpbin.org/get y mostrar: IP, headers y args

import requests # libreria externa, instalar por terminal Python o PowerShell con comando "pip3 install requests"

# url del servicio de prueba
url = "https://httpbin.org/get"

# peticion GET
respuesta = requests.get(url)

# convertir respuesta a formato JSON
datos = respuesta.json()

# mostrar resultados solicitados
print("\nRespuesta del servidor:\n")

print("IP ->", datos["origin"])   # IP desde donde se hizo la peticion
print("\nHeaders ->")             # encabezados HTTP
for clave, valor in datos["headers"].items():
    print(clave + ":", valor)

print("\nArgs ->", datos["args"]) # parametros enviados por URL
