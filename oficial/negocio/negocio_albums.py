"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable):
    """Carga los álbumes en la tabla recibida y la devuelve."""
    respuesta = requests.get(albums_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título']
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 100
        }

        for album in respuesta.json():
            tabla.add_row([album['id'], album['userId'], album['title']])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió álbumes.')
    else:
        print('No se pudieron obtener los álbumes.')

    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    respuesta = requests.get(f'{albums_url}/{album_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el álbum {album_id}.')
    else:
        print(f'No se pudo obtener el álbum {album_id}.')

    return None


def post_albums(user_id, title):
    """Crea un álbum asociado al usuario indicado."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.post(albums_url, json=album)

    if _respuesta_exitosa(respuesta):
        print('Álbum creado con éxito:')
        if respuesta.content:
            print(f'Info del álbum: {respuesta.json()}')
    else:
        print('No se pudo crear el álbum.')


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.put(f'{albums_url}/{album_id}', json=album)

    if _respuesta_exitosa(respuesta):
        print('Álbum actualizado con éxito:')
        if respuesta.content:
            print(f'Info del álbum: {respuesta.json()}')
    else:
        print('No se pudo actualizar el álbum.')


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    respuesta = requests.delete(f'{albums_url}/{album_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Álbum {album_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el álbum.')