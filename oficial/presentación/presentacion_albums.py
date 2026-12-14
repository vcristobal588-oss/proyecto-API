"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_rango(mensaje, minimo, maximo):
    """Solicita un entero dentro del rango indicado."""
    while True:
        valor = _solicitar_entero(mensaje)
        if minimo <= valor <= maximo:
            return valor
        print(f'El valor debe estar entre {minimo} y {maximo}.')


def _solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede estar vacío.')


def _solicitar_id_album():
    """Solicita un ID de álbum entre 1 y 100."""
    return _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)


def _solicitar_id_usuario():
    """Solicita el ID del usuario dueño del álbum."""
    return _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)


def _mostrar_album(album):
    """Muestra un único álbum en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.add_row([album['id'], album['userId'], album['title']])
    print(tabla)


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is None:
        return

    _mostrar_album(album)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título del álbum: ')

    post_albums(id_usuario, titulo)


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    id_album = _solicitar_id_album()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título del álbum: ')

    update_album(id_album, id_usuario, titulo)


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    id_album = _solicitar_id_album()
    delete_album(id_album)