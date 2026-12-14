"""Verifica que todos los módulos, funciones y URLs del proyecto estén en su lugar."""

import importlib

from auxiliares import urls
from auxiliares.menus import grupos

GRUPOS = ['posts', 'comments', 'albums', 'photos', 'todos', 'users']
FUNCIONES_NEGOCIO = {
    'posts': ['get_posts', 'get_post_by_id', 'post_posts', 'update_post', 'delete_post'],
    'comments': ['get_comments', 'get_comment_by_id', 'post_comments', 'update_comment', 'delete_comment'],
    'albums': ['get_albums', 'get_album_by_id', 'post_albums', 'update_album', 'delete_album'],
    'photos': ['get_photos', 'get_photo_by_id', 'post_photos', 'update_photo', 'delete_photo'],
    'todos': ['get_todos', 'get_todo_by_id', 'post_todos', 'update_todo', 'delete_todo'],
    'users': ['get_users', 'get_user_by_id', 'post_users', 'update_user', 'delete_user'],
}

errores = []

for grupo in GRUPOS:
    url_nombre = f'{grupo}_url'
    if not hasattr(urls, url_nombre):
        errores.append(f'Falta {url_nombre} en auxiliares/urls.py')

    try:
        negocio = importlib.import_module(f'negocio.negocio_{grupo}')
        for funcion in FUNCIONES_NEGOCIO[grupo]:
            if not hasattr(negocio, funcion):
                errores.append(f'negocio_{grupo} no tiene {funcion}')
    except ImportError as e:
        errores.append(f'No se pudo importar negocio.negocio_{grupo}: {e}')

    try:
        importlib.import_module(f'presentación.presentacion_{grupo}')
    except ImportError as e:
        errores.append(f'No se pudo importar presentación.presentacion_{grupo}: {e}')

if sorted(grupos.values()) != sorted(GRUPOS):
    errores.append(f'auxiliares/menus.py tiene grupos distintos: {list(grupos.values())}')

try:
    importlib.import_module('presentación.menu_api')
except ImportError as e:
    errores.append(f'No se pudo importar presentación.menu_api: {e}')

if errores:
    print('Se encontraron errores:')
    for error in errores:
        print(f'  - {error}')
else:
    print('Estructura OK: los 6 grupos tienen URL, negocio, presentación y menú.')