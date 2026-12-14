"""Operaciones HTTP para usuarios."""

import requests

from auxiliares.urls import users_url


def _success(response):
    return 200 <= response.status_code < 300


def get_users():
    response = requests.get(users_url)
    if _success(response):
        return response.json()
    print("No se pudieron obtener los usuarios.")
    return []


def get_user_by_id(user_id):
    response = requests.get(f"{users_url}/{user_id}")
    if _success(response):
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
    response = requests.post(users_url, json=payload)
    if _success(response):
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
    response = requests.put(f"{users_url}/{user_id}", json=payload)
    if _success(response):
        print("Usuario actualizado con éxito:")
        print(response.json())
    else:
        print("No se pudo actualizar el usuario.")


def delete_user(user_id):
    response = requests.delete(f"{users_url}/{user_id}")
    if _success(response):
        print(f"Usuario {user_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el usuario.")
