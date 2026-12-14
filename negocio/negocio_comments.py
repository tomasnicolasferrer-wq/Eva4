"""Operaciones HTTP para comentarios."""

import requests

from auxiliares.urls import comments_url


def _success(response):
    return 200 <= response.status_code < 300


def get_comments():
    response = requests.get(comments_url)
    if _success(response):
        return response.json()
    print("No se pudieron obtener los comentarios.")
    return []


def get_comment_by_id(comment_id):
    response = requests.get(f"{comments_url}/{comment_id}")
    if _success(response):
        return response.json()
    print(f"No se pudo obtener el comentario {comment_id}.")
    return None


def post_comment(post_id, name, email, body):
    payload = {"postId": post_id, "name": name, "email": email, "body": body}
    response = requests.post(comments_url, json=payload)
    if _success(response):
        print("Comentario creado con éxito:")
        print(response.json())
    else:
        print("No se pudo crear el comentario.")


def update_comment(comment_id, post_id, name, email, body):
    payload = {"postId": post_id, "name": name, "email": email, "body": body}
    response = requests.put(f"{comments_url}/{comment_id}", json=payload)
    if _success(response):
        print("Comentario actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el comentario.")


def delete_comment(comment_id):
    response = requests.delete(f"{comments_url}/{comment_id}")
    if _success(response):
        print(f"Comentario {comment_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el comentario.")
