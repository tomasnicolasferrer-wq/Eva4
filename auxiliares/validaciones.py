"""Validaciones comunes de entradas de consola."""


def solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def solicitar_id(mensaje, minimo, maximo):
    while True:
        identificador = solicitar_entero(mensaje)
        if minimo <= identificador <= maximo:
            return identificador
        print(f"El ID debe estar entre {minimo} y {maximo}.")


def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El campo no puede estar vacío.")


def solicitar_email(mensaje):
    while True:
        email = solicitar_texto(mensaje)
        if "@" in email and "." in email.rsplit("@", 1)[-1]:
            return email
        print("Ingrese un correo electrónico válido.")
