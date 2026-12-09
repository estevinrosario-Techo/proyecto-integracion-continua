import requests

import app as web


class RespuestaFalsa:
    def __init__(self, datos, codigo=200):
        self._datos = datos
        self.status_code = codigo

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))

    def json(self):
        return self._datos


def cliente():
    web.app.config["TESTING"] = True
    return web.app.test_client()


def test_muestra_mensaje_de_la_api(monkeypatch):
    monkeypatch.setattr(
        web.requests, "get",
        lambda url, timeout: RespuestaFalsa({"mensaje": "Hola desde el contenedor API"}),
    )
    respuesta = cliente().get("/")
    assert respuesta.status_code == 200
    assert "Hola desde el contenedor API" in respuesta.get_data(as_text=True)


def test_responde_503_si_la_api_no_esta_disponible(monkeypatch):
    def falla(url, timeout):
        raise requests.ConnectionError("API caída")

    monkeypatch.setattr(web.requests, "get", falla)
    respuesta = cliente().get("/")
    assert respuesta.status_code == 503


def test_ruta_salud():
    assert cliente().get("/salud").status_code == 200
