from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify(mensaje="Hola desde el contenedor API")


@app.route("/salud")
def salud():
    # Ruta usada por el healthcheck de Docker Compose
    return jsonify(estado="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
