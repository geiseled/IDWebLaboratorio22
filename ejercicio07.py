# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 7: aplicacion WSGI con rutas basicas

from wsgiref.simple_server import make_server

# funcion principal WSGI
def app(environ, start_response):

    # obtener la ruta solicitada
    ruta = environ["PATH_INFO"]

    # ruta /
    if ruta == "/":
        estado = "200 OK"
        respuesta = b"Inicio"
    # ruta /saludo
    elif ruta == "/saludo":
        estado = "200 OK"
        respuesta = b"Hola mundo desde WSGI"
    # cualquier otra ruta
    else:
        estado = "404 Not Found"
        respuesta = b"No encontrado"

    # encabezados HTTP
    encabezados = [
        ("Content-Type", "text/plain; charset=utf-8")
    ]

    # enviar respuesta
    start_response(estado, encabezados)
    return [respuesta]

# crear y levantar el servidor WSGI
servidor = make_server("localhost", 8000, app)
print("Servidor WSGI corriendo en http://localhost:8000")
print("Rutas disponibles:")
print(" /        -> Inicio")
print(" /saludo  -> Hola mundo desde WSGI")
servidor.serve_forever()
