"""Interfaz de usuario para usuarios."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.validaciones import solicitar_email, solicitar_id, solicitar_texto

from negocio.negocio_users import get_users, get_user_by_id, post_user, update_user, delete_user


def _entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def _id(mensaje):
    while True:
        value = _entero(mensaje)
        if 1 <= value <= 10:
            return value
        print("El ID debe estar entre 1 y 10.")


def _address_and_company():
    address = {
        "street": input("Calle: "),
        "suite": input("Departamento: "),
        "city": input("Ciudad: "),
        "zipcode": input("Código postal: "),
        "geo": {"lat": input("Latitud: "), "lng": input("Longitud: ")},
    }
    company = {
        "name": input("Empresa: "),
        "catchPhrase": input("Eslogan: "),
        "bs": input("Actividad: "),
    }
    return address, company


def _add_user_row(table, item):
    address = item.get("address", {})
    company = item.get("company", {})
    table.add_row([
        item["id"], item["name"], item["username"], item["email"],
        f"{address.get('street', '')}, {address.get('city', '')}",
        item.get("phone", ""), item.get("website", ""), company.get("name", ""),
    ])


def obtener_users():
    table = PrettyTable(hrules=HRuleStyle.ALL)
    table.field_names = ["ID", "Nombre", "Usuario", "Email", "Dirección", "Teléfono", "Web", "Empresa"]
    for item in get_users():
        _add_user_row(table, item)
    if table.rows:
        print(table)


def obtener_user_por_id():
    item = get_user_by_id(_id("Ingrese ID del usuario [1-10]: "))
    if item:
        table = PrettyTable(hrules=HRuleStyle.ALL)
        table.field_names = ["ID", "Nombre", "Usuario", "Email", "Dirección", "Teléfono", "Web", "Empresa"]
        _add_user_row(table, item)
        print(table)


def crear_user():
    name = solicitar_texto("Nombre completo: ")
    username = solicitar_texto("Nombre de usuario: ")
    email = solicitar_email("Email: ")
    address, company = _address_and_company()
    post_user(name, username, email, address, input("Teléfono: "), input("Sitio web: "), company)


def actualizar_user():
    user_id = solicitar_id("Ingrese ID del usuario [1-10]: ", 1, 10)
    name = solicitar_texto("Nuevo nombre completo: ")
    username = solicitar_texto("Nuevo nombre de usuario: ")
    email = solicitar_email("Nuevo email: ")
    address, company = _address_and_company()
    update_user(user_id, name, username, email, address, input("Nuevo teléfono: "), input("Nuevo sitio web: "), company)


def eliminar_user():
    delete_user(_id("Ingrese ID del usuario [1-10]: "))
