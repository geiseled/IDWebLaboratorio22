# Autor: Pacheco Medina Geisel Reymar
# Ejercicio 6: servidor HTTP que recibe un JSON y devuelve la suma

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class ServidorSuma(BaseHTTPRequestHandler): # clase que maneja las peticiones HTTP
    # manejar peticiones POST
    def do_POST(self):
        # solo aceptamos la ruta /sumar
        if self.path == "/sumar":
            try:
                # leer longitud del cuerpo del mensaje
                longitud = int(self.headers.get("Content-Length", 0))
                # leer el cuerpo del POST
                cuerpo = self.rfile.read(longitud)
                # convertir JSON a diccionario
                datos = json.loads(cuerpo)
                # obtener valores a y b
                a = datos.get("a")
                b = datos.get("b")
                # validar que sean numeros
                if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                    raise ValueError("Valores invalidos")
                # calcular suma
                resultado = a + b
                # preparar respuesta
                respuesta = {
                    "resultado": resultado
                }

                # enviar respuesta OK
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(respuesta).encode("utf-8"))

            except ValueError: # error por valores invalidos
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                error = {
                    "error": "Los valores a y b deben ser numeros"
                }
                self.wfile.write(json.dumps(error).encode("utf-8"))

            except Exception:  # cualquier otro error
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                error = {
                    "error": "Error interno del servidor"
                }
                self.wfile.write(json.dumps(error).encode("utf-8"))

        else: # ruta no valida
            self.send_response(404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Ruta no encontrada")

# crear el servidor
servidor = HTTPServer(("localhost", 8000), ServidorSuma)
print("Servidor corriendo en http://localhost:8000")
print("Ruta disponible:")
print(" POST /sumar  -> recibe JSON con a y b y devuelve la suma")
servidor.serve_forever()
