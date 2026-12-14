"""Operaciones HTTP para fotos."""

from auxiliares.urls import photos_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_photos():
    response = solicitar("GET", photos_url)
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print("No se pudieron obtener las fotos.")
    return []


def get_photo_by_id(photo_id):
    response = solicitar("GET", f"{photos_url}/{photo_id}")
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print(f"No se pudo obtener la foto {photo_id}.")
    return None


def post_photo(album_id, title, url, thumbnail_url):
    payload = {"albumId": album_id, "title": title, "url": url, "thumbnailUrl": thumbnail_url}
    response = solicitar("POST", photos_url, json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Foto creada con éxito:")
        print(response.json())
    else:
        print("No se pudo crear la foto.")


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    payload = {"albumId": album_id, "title": title, "url": url, "thumbnailUrl": thumbnail_url}
    response = solicitar("PUT", f"{photos_url}/{photo_id}", json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Foto actualizada con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar la foto.")


def delete_photo(photo_id):
    response = solicitar("DELETE", f"{photos_url}/{photo_id}")
    if response is not None and respuesta_exitosa(response):
        print(f"Foto {photo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la foto.")
