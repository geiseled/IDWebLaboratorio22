# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 8: servidor WSGI para API de libros

from wsgiref.simple_server import make_server
from app_libros import app

# crear servidor WSGI
servidor = make_server("localhost", 8000, app)
print("Servidor WSGI de libros corriendo en http://localhost:8000")
print("Rutas disponibles:")
print(" GET  /libros")
print(" GET  /libros/<id>")
print(" POST /libros")
servidor.serve_forever()
