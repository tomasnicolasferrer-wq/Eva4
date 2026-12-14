"""Interfaz de usuario para tareas."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.validaciones import solicitar_id, solicitar_texto

from negocio.negocio_todos import get_todos, get_todo_by_id, post_todo, update_todo, delete_todo


def _entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def _id(mensaje, minimo, maximo):
    while True:
        value = _entero(mensaje)
        if minimo <= value <= maximo:
            return value
        print(f"El ID debe estar entre {minimo} y {maximo}.")


def _booleano(mensaje):
    while True:
        value = input(mensaje).strip().lower()
        if value in ("true", "si", "sí", "1"):
            return True
        if value in ("false", "no", "0"):
            return False
        print("Ingrese true/false, sí/no o 1/0.")


def obtener_todos():
    table = PrettyTable(hrules=HRuleStyle.ALL)
    table.field_names = ["ID", "Usuario", "Título", "Completada"]
    for item in get_todos():
        table.add_row([item["id"], item["userId"], item["title"], item["completed"]])
    if table.rows:
        print(table)


def obtener_todo_por_id():
    item = get_todo_by_id(_id("Ingrese ID de la tarea [1-200]: ", 1, 200))
    if item:
        table = PrettyTable(hrules=HRuleStyle.ALL)
        table.field_names = ["ID", "Usuario", "Título", "Completada"]
        table.add_row([item["id"], item["userId"], item["title"], item["completed"]])
        print(table)


def crear_todo():
    post_todo(
        solicitar_id("Ingrese ID de usuario [1-10]: ", 1, 10),
        solicitar_texto("Título: "),
        _booleano("Completada (true/false): "),
    )


def actualizar_todo():
    todo_id = solicitar_id("Ingrese ID de la tarea [1-200]: ", 1, 200)
    user_id = solicitar_id("Ingrese ID de usuario [1-10]: ", 1, 10)
    update_todo(
        todo_id,
        user_id,
        solicitar_texto("Nuevo título: "),
        _booleano("Completada (true/false): "),
    )


def eliminar_todo():
    delete_todo(_id("Ingrese ID de la tarea [1-200]: ", 1, 200))
