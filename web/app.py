import requests
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    # "api" es el nombre del servicio en docker-compose.yml
    respuesta = requests.get("http://api:5000/", timeout=5)
    return f"El contenedor web recibió: {respuesta.json()['mensaje']}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
