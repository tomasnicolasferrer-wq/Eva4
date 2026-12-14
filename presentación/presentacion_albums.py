"""Interfaz de usuario para álbumes."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.validaciones import solicitar_id, solicitar_texto

from negocio.negocio_albums import get_albums, get_album_by_id, post_album, update_album, delete_album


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


def obtener_albums():
    table = PrettyTable(hrules=HRuleStyle.ALL)
    table.field_names = ["ID", "Usuario", "Título"]
    for item in get_albums():
        table.add_row([item["id"], item["userId"], item["title"]])
    if table.rows:
        print(table)


def obtener_album_por_id():
    item = get_album_by_id(_id("Ingrese ID del álbum [1-100]: ", 1, 100))
    if item:
        table = PrettyTable(hrules=HRuleStyle.ALL)
        table.field_names = ["ID", "Usuario", "Título"]
        table.add_row([item["id"], item["userId"], item["title"]])
        print(table)


def crear_album():
    post_album(solicitar_id("Ingrese ID de usuario [1-10]: ", 1, 10), solicitar_texto("Título: "))


def actualizar_album():
    album_id = solicitar_id("Ingrese ID del álbum [1-100]: ", 1, 100)
    user_id = solicitar_id("Ingrese ID de usuario [1-10]: ", 1, 10)
    update_album(album_id, user_id, solicitar_texto("Nuevo título: "))


def eliminar_album():
    delete_album(_id("Ingrese ID del álbum [1-100]: ", 1, 100))
