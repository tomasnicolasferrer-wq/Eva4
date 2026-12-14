"""Operaciones HTTP para álbumes."""

from auxiliares.urls import albums_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_albums():
    response = solicitar("GET", albums_url)
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print("No se pudieron obtener los álbumes.")
    return []


def get_album_by_id(album_id):
    response = solicitar("GET", f"{albums_url}/{album_id}")
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print(f"No se pudo obtener el álbum {album_id}.")
    return None


def post_album(user_id, title):
    response = solicitar("POST", albums_url, json={"userId": user_id, "title": title})
    if response is not None and respuesta_exitosa(response):
        print("Álbum creado con éxito:")
        print(response.json())
    else:
        print("No se pudo crear el álbum.")


def update_album(album_id, user_id, title):
    response = solicitar("PUT", f"{albums_url}/{album_id}", json={"userId": user_id, "title": title})
    if response is not None and respuesta_exitosa(response):
        print("Álbum actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el álbum.")


def delete_album(album_id):
    response = solicitar("DELETE", f"{albums_url}/{album_id}")
    if response is not None and respuesta_exitosa(response):
        print(f"Álbum {album_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el álbum.")
