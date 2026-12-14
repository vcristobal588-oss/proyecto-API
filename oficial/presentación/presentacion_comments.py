"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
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


def _solicitar_email():
    """Solicita un email con formato básico válido."""
    while True:
        email = input('Email: ').strip()
        dominio = email.split('@')[-1]
        if '@' in email and '.' in dominio:
            return email
        print('Ingrese un email válido, por ejemplo nombre@dominio.cl.')


def _solicitar_id_comentario():
    """Solicita un ID de comentario entre 1 y 500."""
    return _solicitar_rango('Ingrese ID del comentario [1-500]: ', 1, 500)


def _solicitar_id_publicacion():
    """Solicita el ID de la publicación a la que pertenece el comentario."""
    return _solicitar_rango('Ingrese ID de la publicación [1-100]: ', 1, 100)


def _mostrar_comentario(comentario):
    """Muestra un único comentario en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
    tabla.add_row([
        comentario['id'],
        comentario['postId'],
        comentario['name'],
        comentario['email'],
        comentario['body']
    ])
    print(tabla)


def obtener_comentarios():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comentarios = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comentarios = get_comments(tabla_comentarios)

    if len(tabla_comentarios.rows) > 0:
        print(tabla_comentarios)


def obtener_comentario_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comentario = _solicitar_id_comentario()
    comentario = get_comment_by_id(id_comentario)
    if comentario is None:
        return

    _mostrar_comentario(comentario)


def crear_comentario():
    """Solicita los datos requeridos y crea un comentario."""
    id_publicacion = _solicitar_id_publicacion()
    nombre = _solicitar_texto('Nombre: ')
    email = _solicitar_email()
    contenido = _solicitar_texto('Contenido del comentario: ')

    post_comments(id_publicacion, nombre, email, contenido)


def actualizar_comentario():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comentario = _solicitar_id_comentario()
    id_publicacion = _solicitar_id_publicacion()
    nombre = _solicitar_texto('Nuevo nombre: ')
    email = _solicitar_email()
    contenido = _solicitar_texto('Nuevo contenido del comentario: ')

    update_comment(id_comentario, id_publicacion, nombre, email, contenido)


def eliminar_comentario():
    """Solicita el ID de un comentario y lo elimina."""
    id_comentario = _solicitar_id_comentario()
    delete_comment(id_comentario)


