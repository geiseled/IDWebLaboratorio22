# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 4: listar los primeros 10 pokemon usando PokeAPI

import requests

# url base de la PokeAPI con limite de 10 pokemon
url = "https://pokeapi.co/api/v2/pokemon"
parametros = {
    "limit": 10
}

# realizar peticion GET
respuesta = requests.get(url, params=parametros)

# verificar que la peticion fue exitosa
if respuesta.status_code == 200:
    datos = respuesta.json()  # convertir respuesta a diccionario

    lista_pokemon = datos["results"]  # lista de pokemon

    print("\nListado de los primeros 10 Pokemon:\n")

    contador = 1
    for pokemon in lista_pokemon:
        print(contador, "->", pokemon["name"])
        contador += 1

else:
    print("Error al consultar la PokeAPI")
    print("Codigo de estado:", respuesta.status_code)
