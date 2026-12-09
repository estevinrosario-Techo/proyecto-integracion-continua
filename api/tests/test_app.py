from app import app


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_raiz_devuelve_mensaje():
    respuesta = cliente().get("/")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"mensaje": "Hola desde el contenedor API"}


def test_ruta_salud():
    respuesta = cliente().get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["estado"] == "ok"
