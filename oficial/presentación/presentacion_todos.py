"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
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


def _solicitar_si_no(mensaje):
    """Solicita una respuesta s/n y la devuelve como booleano."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Ingrese s (sí) o n (no).')


def _solicitar_id_todo():
    """Solicita un ID de tarea entre 1 y 200."""
    return _solicitar_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)


def _solicitar_id_usuario():
    """Solicita el ID del usuario dueño de la tarea."""
    return _solicitar_rango('Ingrese ID de usuario [1-10]: ', 1, 10)


def _mostrar_todo(todo):
    """Muestra una única tarea en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    completada = 'Sí' if todo['completed'] else 'No'
    tabla.add_row([todo['id'], todo['userId'], todo['title'], completada])
    print(tabla)


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    _mostrar_todo(todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título de la tarea: ')
    completada = _solicitar_si_no('¿Está completada? (s/n): ')

    post_todos(id_usuario, titulo, completada)


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_todo = _solicitar_id_todo()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título de la tarea: ')
    completada = _solicitar_si_no('¿Está completada? (s/n): ')

    update_todo(id_todo, id_usuario, titulo, completada)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)