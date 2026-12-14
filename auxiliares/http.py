"""Acceso HTTP con manejo uniforme de errores."""

import requests


TIMEOUT_SECONDS = 15


def respuesta_exitosa(response):
    return 200 <= response.status_code < 300


def solicitar(method, url, json=None):
    try:
        return requests.request(method, url, json=json, timeout=TIMEOUT_SECONDS)
    except requests.RequestException as error:
        print(f"Error de conexión con JSONPlaceholder: {error}")
        return None
