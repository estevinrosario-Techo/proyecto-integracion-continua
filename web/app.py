import os

import requests
from flask import Flask

app = Flask(__name__)

# "api" es el nombre del servicio en docker-compose.yml.
# Se puede cambiar con una variable de entorno sin tocar el código.
API_URL = os.environ.get("API_URL", "http://api:5000/")


@app.route("/")
def index():
    try:
        respuesta = requests.get(API_URL, timeout=5)
        respuesta.raise_for_status()
        mensaje = respuesta.json()["mensaje"]
    except (requests.RequestException, KeyError, ValueError):
        return "El contenedor web no pudo comunicarse con la API", 503
    return f"El contenedor web recibió: {mensaje}"


@app.route("/salud")
def salud():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
