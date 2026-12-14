"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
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


def _solicitar_url(mensaje):
    """Solicita una URL que comience con http:// o https://."""
    while True:
        url = input(mensaje).strip()
        if url.startswith(('http://', 'https://')):
            return url
        print('Ingrese una URL válida que comience con http:// o https://.')


def _solicitar_id_foto():
    """Solicita un ID de foto entre 1 y 5000."""
    return _solicitar_rango('Ingrese ID de la foto [1-5000]: ', 1, 5000)


def _solicitar_id_album():
    """Solicita el ID del álbum al que pertenece la foto."""
    return _solicitar_rango('Ingrese ID del álbum [1-100]: ', 1, 100)


def _mostrar_foto(foto):
    """Muestra una única foto en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
    tabla.add_row([
        foto['id'],
        foto['albumId'],
        foto['title'],
        foto['url'],
        foto['thumbnailUrl']
    ])
    print(tabla)


def obtener_fotos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_fotos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_fotos = get_photos(tabla_fotos)

    if len(tabla_fotos.rows) > 0:
        print(tabla_fotos)


def obtener_foto_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_foto = _solicitar_id_foto()
    foto = get_photo_by_id(id_foto)
    if foto is None:
        return

    _mostrar_foto(foto)


def crear_foto():
    """Solicita los datos requeridos y crea una foto."""
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Título de la foto: ')
    url = _solicitar_url('URL de la foto: ')
    url_miniatura = _solicitar_url('URL de la miniatura: ')

    post_photos(id_album, titulo, url, url_miniatura)


def actualizar_foto():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_foto = _solicitar_id_foto()
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Nuevo título de la foto: ')
    url = _solicitar_url('Nueva URL de la foto: ')
    url_miniatura = _solicitar_url('Nueva URL de la miniatura: ')

    update_photo(id_foto, id_album, titulo, url, url_miniatura)


def eliminar_foto():
    """Solicita el ID de una foto y la elimina."""
    id_foto = _solicitar_id_foto()
    delete_photo(id_foto)