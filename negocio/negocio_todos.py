"""Operaciones HTTP para tareas."""

import requests

from auxiliares.urls import todos_url


def _success(response):
    return 200 <= response.status_code < 300


def get_todos():
    response = requests.get(todos_url)
    if _success(response):
        return response.json()
    print("No se pudieron obtener las tareas.")
    return []


def get_todo_by_id(todo_id):
    response = requests.get(f"{todos_url}/{todo_id}")
    if _success(response):
        return response.json()
    print(f"No se pudo obtener la tarea {todo_id}.")
    return None


def post_todo(user_id, title, completed):
    response = requests.post(todos_url, json={"userId": user_id, "title": title, "completed": completed})
    if _success(response):
        print("Tarea creada con éxito:")
        print(response.json())
    else:
        print("No se pudo crear la tarea.")


def update_todo(todo_id, user_id, title, completed):
    payload = {"userId": user_id, "title": title, "completed": completed}
    response = requests.put(f"{todos_url}/{todo_id}", json=payload)
    if _success(response):
        print("Tarea actualizada con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar la tarea.")


def delete_todo(todo_id):
    response = requests.delete(f"{todos_url}/{todo_id}")
    if _success(response):
        print(f"Tarea {todo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la tarea.")
