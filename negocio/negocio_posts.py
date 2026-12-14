"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import posts_url
from auxiliares.http import respuesta_exitosa, solicitar


def get_posts(tabla:PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    respuesta = solicitar("GET", posts_url)

    if respuesta is not None and respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id','Id Usuario','Título','Contenido']
        tabla.max_width = {
            'Id':10,
            'Id Usuario':10,
            'Título':30,
            'Contenido':100
        }
        
        for post in respuesta.json():
            tabla.add_row([post['id'], post['userId'], post['title'], post['body']])
    elif respuesta is not None and respuesta_exitosa(respuesta):
        print('La API no devolvió publicaciones.')
    else:
        print('No se pudieron obtener las publicaciones.')

    return tabla


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""
    respuesta = solicitar("GET", f"{posts_url}/{post_id}")

    if respuesta is not None and respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta is not None and respuesta_exitosa(respuesta):
        print(f'La API no devolvió la publicación {post_id}.')
    else:
        print(f'No se pudo obtener la publicación {post_id}.')

    return None


def post_posts(userId, title, body):
    """Crea una publicación asociada al usuario indicado."""
    post = {
        'userId':userId,
        'title':title,
        'body':body
    }
    respuesta = solicitar("POST", posts_url, json=post)

    if respuesta is not None and respuesta_exitosa(respuesta):
        print('Publicación creada con éxito:')
        if respuesta.content:
            print(f'Info de la publicación: {respuesta.json()}')
    else:
        print('No se pudo crear la publicación.')

def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""
    post = {
        'userId':user_id,
        'title':title,
        'body':body
    }
    respuesta = solicitar("PUT", f"{posts_url}/{post_id}", json=post)

    if respuesta is not None and respuesta_exitosa(respuesta):
        print('Publicación actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la publicación: {respuesta.json()}')
    else:
        print('No se pudo actualizar la publicación.')

def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    respuesta = solicitar("DELETE", f"{posts_url}/{post_id}")

    if respuesta is not None and respuesta_exitosa(respuesta):
        print(f'Publicación {post_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la publicación.')

