"""Interfaz de usuario para fotos."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.validaciones import solicitar_id, solicitar_texto

from negocio.negocio_photos import get_photos, get_photo_by_id, post_photo, update_photo, delete_photo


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


def obtener_photos():
    table = PrettyTable(hrules=HRuleStyle.ALL)
    table.field_names = ["ID", "Álbum", "Título", "URL", "Miniatura"]
    for item in get_photos():
        table.add_row([item["id"], item["albumId"], item["title"], item["url"], item["thumbnailUrl"]])
    if table.rows:
        print(table)


def obtener_photo_por_id():
    item = get_photo_by_id(_id("Ingrese ID de la foto [1-5000]: ", 1, 5000))
    if item:
        table = PrettyTable(hrules=HRuleStyle.ALL)
        table.field_names = ["ID", "Álbum", "Título", "URL", "Miniatura"]
        table.add_row([item["id"], item["albumId"], item["title"], item["url"], item["thumbnailUrl"]])
        print(table)


def crear_photo():
    album_id = solicitar_id("Ingrese ID del álbum [1-100]: ", 1, 100)
    post_photo(
        album_id,
        solicitar_texto("Título: "),
        solicitar_texto("URL: "),
        solicitar_texto("URL miniatura: "),
    )


def actualizar_photo():
    photo_id = solicitar_id("Ingrese ID de la foto [1-5000]: ", 1, 5000)
    album_id = solicitar_id("Ingrese ID del álbum [1-100]: ", 1, 100)
    update_photo(
        photo_id,
        album_id,
        solicitar_texto("Nuevo título: "),
        solicitar_texto("Nueva URL: "),
        solicitar_texto("Nueva URL miniatura: "),
    )


def eliminar_photo():
    delete_photo(_id("Ingrese ID de la foto [1-5000]: ", 1, 5000))
