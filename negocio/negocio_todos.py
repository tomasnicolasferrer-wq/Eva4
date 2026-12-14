"""Operaciones HTTP para tareas."""

from auxiliares.urls import todos_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_todos():
    response = solicitar("GET", todos_url)
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print("No se pudieron obtener las tareas.")
    return []


def get_todo_by_id(todo_id):
    response = solicitar("GET", f"{todos_url}/{todo_id}")
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print(f"No se pudo obtener la tarea {todo_id}.")
    return None


def post_todo(user_id, title, completed):
    response = solicitar("POST", todos_url, json={"userId": user_id, "title": title, "completed": completed})
    if response is not None and respuesta_exitosa(response):
        print("Tarea creada con éxito:")
        print(response.json())
    else:
        print("No se pudo crear la tarea.")


def update_todo(todo_id, user_id, title, completed):
    payload = {"userId": user_id, "title": title, "completed": completed}
    response = solicitar("PUT", f"{todos_url}/{todo_id}", json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Tarea actualizada con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar la tarea.")


def delete_todo(todo_id):
    response = solicitar("DELETE", f"{todos_url}/{todo_id}")
    if response is not None and respuesta_exitosa(response):
        print(f"Tarea {todo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la tarea.")
