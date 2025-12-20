# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 8: API WSGI para gestion de libros

import json

# lista de libros en memoria
libros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949},
    {"id": 2, "titulo": "La Ciudad y los Perros", "autor": "Vargas Llosa", "anio": 1963},
    {"id": 3, "titulo": "La Metamorfosis", "autor": "Franz Kafka", "anio": 1915},
    {"id": 4, "titulo": "Los rios profundos", "autor": "Jose Maria Arguedas", "anio": 1958},
    {"id": 5, "titulo": "Conversacion en la Catedral", "autor": "Vargas Llosa", "anio": 1969},
    {"id": 6, "titulo": "Tradiciones peruanas", "autor": "Ricardo Palma", "anio": 1872},
    {"id": 7, "titulo": "Trilce", "autor": "Cesar Vallejo", "anio": 1922}
]

# funcion WSGI principal
def app(environ, start_response):
    metodo = environ["REQUEST_METHOD"]
    ruta = environ["PATH_INFO"]
    # GET /libros -> listar todos los libros
    if metodo == "GET" and ruta == "/libros":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros, indent=4).encode("utf-8")]
    # GET /libros/<id> -> consultar libro por id
    if metodo == "GET" and ruta.startswith("/libros/"):
        try:
            id_libro = int(ruta.split("/")[-1])
            for libro in libros:
                if libro["id"] == id_libro:
                    start_response("200 OK", [("Content-Type", "application/json")])
                    return [json.dumps(libro, indent=4).encode("utf-8")]
            # libro no encontrado
            start_response("404 Not Found", [("Content-Type", "text/plain")])
            return [b"Libro no encontrado"]
        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"ID invalido"]

    # POST /libros -> registrar nuevo libro
    if metodo == "POST" and ruta == "/libros":
        length = int(environ.get("CONTENT_LENGTH", 0))
        body = environ["wsgi.input"].read(length)

        try:
            datos = json.loads(body)
            nuevo_id = libros[-1]["id"] + 1
            nuevo_libro = {
                "id": nuevo_id,
                "titulo": datos["titulo"],
                "autor": datos["autor"],
                "anio": datos["anio"]
            }
            libros.append(nuevo_libro)
            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_libro, indent=4).encode("utf-8")]
        except (KeyError, json.JSONDecodeError):
            start_response("400 Bad Request", [("Content-Type", "text/plain")])
            return [b"JSON invalido"]

    # ruta no encontrada
    start_response("404 Not Found", [("Content-Type", "text/plain")])
    return [b"Ruta no encontrada"]
