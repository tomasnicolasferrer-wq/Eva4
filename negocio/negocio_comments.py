"""Operaciones HTTP para comentarios."""

from auxiliares.urls import comments_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_comments():
    response = solicitar("GET", comments_url)
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print("No se pudieron obtener los comentarios.")
    return []


def get_comment_by_id(comment_id):
    response = solicitar("GET", f"{comments_url}/{comment_id}")
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print(f"No se pudo obtener el comentario {comment_id}.")
    return None


def post_comment(post_id, name, email, body):
    payload = {"postId": post_id, "name": name, "email": email, "body": body}
    response = solicitar("POST", comments_url, json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Comentario creado con éxito:")
        print(response.json())
    else:
        print("No se pudo crear el comentario.")


def update_comment(comment_id, post_id, name, email, body):
    payload = {"postId": post_id, "name": name, "email": email, "body": body}
    response = solicitar("PUT", f"{comments_url}/{comment_id}", json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Comentario actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el comentario.")


def delete_comment(comment_id):
    response = solicitar("DELETE", f"{comments_url}/{comment_id}")
    if response is not None and respuesta_exitosa(response):
        print(f"Comentario {comment_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el comentario.")
