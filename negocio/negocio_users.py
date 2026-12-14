"""Operaciones HTTP para usuarios."""

from auxiliares.urls import users_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_users():
    response = solicitar("GET", users_url)
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print("No se pudieron obtener los usuarios.")
    return []


def get_user_by_id(user_id):
    response = solicitar("GET", f"{users_url}/{user_id}")
    if response is not None and respuesta_exitosa(response):
        return response.json()
    print(f"No se pudo obtener el usuario {user_id}.")
    return None


def post_user(name, username, email, address, phone, website, company):
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    response = solicitar("POST", users_url, json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Usuario creado con éxito:")
        print(response.json())
    else:
        print("No se pudo crear el usuario.")


def update_user(user_id, name, username, email, address, phone, website, company):
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    response = solicitar("PUT", f"{users_url}/{user_id}", json=payload)
    if response is not None and respuesta_exitosa(response):
        print("Usuario actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el usuario.")


def delete_user(user_id):
    response = solicitar("DELETE", f"{users_url}/{user_id}")
    if response is not None and respuesta_exitosa(response):
        print(f"Usuario {user_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el usuario.")
