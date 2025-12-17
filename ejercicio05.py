# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 5: servidor HTTP con HTML y JSON

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

# clase que maneja las peticiones HTTP
class MiServidor(BaseHTTPRequestHandler):
    # manejar peticiones GET
    def do_GET(self):
        # ruta principal -> HTML estatico
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()

            html = """
            <html>
                <head>
                    <title>Servidor Python</title>
                </head>
                <body>
                    <h1>Hola desde Python</h1>
                    <p>Servidor HTTP from http.server</p>
                </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))

        # ruta /saludo -> JSON
        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            respuesta = {
                "msg": "Hola"
            }
            self.wfile.write(json.dumps(respuesta).encode("utf-8"))

        # cualquier otra ruta -> error 404
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Ruta no encontrada")

# crear y levantar el servidor
servidor = HTTPServer(("localhost", 8000), MiServidor)

print("Servidor corriendo en http://localhost:8000")
print("Rutas disponibles:")
print(" /        -> HTML")
print(" /saludo  -> JSON")
servidor.serve_forever()
