"""Operaciones HTTP para fotos."""

import requests

from auxiliares.urls import photos_url


def _success(response):
    return 200 <= response.status_code < 300


def get_photos():
    response = requests.get(photos_url)
    if _success(response):
        return response.json()
    print("No se pudieron obtener las fotos.")
    return []


def get_photo_by_id(photo_id):
    response = requests.get(f"{photos_url}/{photo_id}")
    if _success(response):
        return response.json()
    print(f"No se pudo obtener la foto {photo_id}.")
    return None


def post_photo(album_id, title, url, thumbnail_url):
    payload = {"albumId": album_id, "title": title, "url": url, "thumbnailUrl": thumbnail_url}
    response = requests.post(photos_url, json=payload)
    if _success(response):
        print("Foto creada con éxito:")
        print(response.json())
    else:
        print("No se pudo crear la foto.")


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    payload = {"albumId": album_id, "title": title, "url": url, "thumbnailUrl": thumbnail_url}
    response = requests.put(f"{photos_url}/{photo_id}", json=payload)
    if _success(response):
        print("Foto actualizada con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar la foto.")


def delete_photo(photo_id):
    response = requests.delete(f"{photos_url}/{photo_id}")
    if _success(response):
        print(f"Foto {photo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la foto.")
