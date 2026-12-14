"""Operaciones HTTP para álbumes."""

import requests

from auxiliares.urls import albums_url


def _success(response):
    return 200 <= response.status_code < 300


def get_albums():
    response = requests.get(albums_url)
    if _success(response):
        return response.json()
    print("No se pudieron obtener los álbumes.")
    return []


def get_album_by_id(album_id):
    response = requests.get(f"{albums_url}/{album_id}")
    if _success(response):
        return response.json()
    print(f"No se pudo obtener el álbum {album_id}.")
    return None


def post_album(user_id, title):
    response = requests.post(albums_url, json={"userId": user_id, "title": title})
    if _success(response):
        print("Álbum creado con éxito:")
        print(response.json())
    else:
        print("No se pudo crear el álbum.")


def update_album(album_id, user_id, title):
    response = requests.put(f"{albums_url}/{album_id}", json={"userId": user_id, "title": title})
    if _success(response):
        print("Álbum actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el álbum.")


def delete_album(album_id):
    response = requests.delete(f"{albums_url}/{album_id}")
    if _success(response):
        print(f"Álbum {album_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el álbum.")
