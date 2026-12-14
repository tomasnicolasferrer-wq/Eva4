"""Interfaz de usuario para comentarios."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.validaciones import solicitar_email, solicitar_id, solicitar_texto

from negocio.negocio_comments import (
    get_comments, get_comment_by_id, post_comment, update_comment, delete_comment,
)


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


def obtener_comments():
    table = PrettyTable(hrules=HRuleStyle.ALL)
    table.field_names = ["ID", "Post", "Nombre", "Email", "Comentario"]
    for item in get_comments():
        table.add_row([item["id"], item["postId"], item["name"], item["email"], item["body"]])
    if table.rows:
        print(table)


def obtener_comment_por_id():
    item = get_comment_by_id(_id("Ingrese ID del comentario [1-500]: ", 1, 500))
    if item:
        table = PrettyTable(hrules=HRuleStyle.ALL)
        table.field_names = ["ID", "Post", "Nombre", "Email", "Comentario"]
        table.add_row([item["id"], item["postId"], item["name"], item["email"], item["body"]])
        print(table)


def crear_comment():
    post_id = _id("Ingrese ID del post [1-100]: ", 1, 100)
    post_comment(post_id, solicitar_texto("Nombre: "), solicitar_email("Email: "), solicitar_texto("Comentario: "))


def actualizar_comment():
    comment_id = _id("Ingrese ID del comentario [1-500]: ", 1, 500)
    post_id = _id("Ingrese ID del post [1-100]: ", 1, 100)
    update_comment(
        comment_id,
        post_id,
        solicitar_texto("Nuevo nombre: "),
        solicitar_email("Nuevo email: "),
        solicitar_texto("Nuevo comentario: "),
    )


def eliminar_comment():
    delete_comment(_id("Ingrese ID del comentario [1-500]: ", 1, 500))
