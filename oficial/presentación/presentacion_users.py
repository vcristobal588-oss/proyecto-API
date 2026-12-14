"""Interfaz de usuario para las operaciones disponibles sobre users."""

import re

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)


LETRAS = 'A-Za-zÁÉÍÓÚáéíóúÑñÜü'

PATRON_NOMBRE = re.compile(rf"[{LETRAS}][{LETRAS} .'\-]{{1,49}}")
PATRON_USUARIO = re.compile(r"[A-Za-z0-9_.]{3,20}")
PATRON_SITIO = re.compile(r"(https?://)?[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+(/\S*)?")
PATRON_CALLE = re.compile(rf"[{LETRAS}0-9 .,°#\-]{{3,50}}")
PATRON_CIUDAD = re.compile(rf"[{LETRAS}][{LETRAS} .'\-]{{1,29}}")
PATRON_CODIGO_POSTAL = re.compile(r"[A-Za-z0-9\-]{3,10}")
PATRON_EMPRESA = re.compile(rf"[{LETRAS}0-9&.,'\- ]{{2,50}}")
PATRON_TELEFONO = re.compile(r"\+?(?:[ ()\-]*\d){7,15}[ ()\-]*")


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


def _solicitar_dato(mensaje, patron, mensaje_error):
    """Solicita un dato que cumpla el patrón indicado."""
    while True:
        texto = input(mensaje).strip()
        if texto and patron.fullmatch(texto):
            return texto
        print(mensaje_error)


def _solicitar_email():
    """Solicita un email con formato básico válido."""
    while True:
        email = input('Email: ').strip()
        dominio = email.split('@')[-1]
        if '@' in email and '.' in dominio:
            return email
        print('Ingrese un email válido, por ejemplo nombre@dominio.cl.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario entre 1 y 10."""
    return _solicitar_rango('Ingrese ID del usuario [1-10]: ', 1, 10)


def _solicitar_datos_usuario():
    """Solicita los datos del usuario, incluyendo dirección y empresa."""
    nombre = _solicitar_dato(
        'Nombre: ', PATRON_NOMBRE,
        'Use solo letras, espacios, apóstrofes o guiones (2 a 50 caracteres).'
    )
    username = _solicitar_dato(
        'Nombre de usuario: ', PATRON_USUARIO,
        'Use entre 3 y 20 caracteres: letras, números, guion bajo o punto.'
    )
    email = _solicitar_email()
    telefono = _solicitar_dato(
        'Teléfono: ', PATRON_TELEFONO,
        'Ingrese entre 7 y 15 dígitos. Puede usar +, espacios, paréntesis o guiones.'
    )
    sitio = _solicitar_dato(
        'Sitio web: ', PATRON_SITIO,
        'Ingrese un dominio válido, por ejemplo ejemplo.cl o https://ejemplo.cl.'
    )

    print('--- Dirección ---')
    calle = _solicitar_dato(
        'Calle: ', PATRON_CALLE,
        'Use entre 3 y 50 caracteres: letras, números, espacios y . , ° # -.'
    )
    ciudad = _solicitar_dato(
        'Ciudad: ', PATRON_CIUDAD,
        'Use solo letras, espacios, apóstrofes o guiones (2 a 30 caracteres).'
    )
    codigo_postal = _solicitar_dato(
        'Código postal: ', PATRON_CODIGO_POSTAL,
        'Use entre 3 y 10 caracteres: letras, números o guion.'
    )

    print('--- Empresa ---')
    nombre_empresa = _solicitar_dato(
        'Nombre de la empresa: ', PATRON_EMPRESA,
        'Use entre 2 y 50 caracteres: letras, números y & . , \' -.'
    )

    address = {
        'street': calle,
        'suite': '',
        'city': ciudad,
        'zipcode': codigo_postal,
        'geo': {'lat': '0', 'lng': '0'}
    }
    company = {
        'name': nombre_empresa,
        'catchPhrase': '',
        'bs': ''
    }
    return nombre, username, email, telefono, sitio, address, company


def _mostrar_usuario(usuario):
    """Muestra un único usuario: tabla general, dirección y empresa."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Teléfono', 'Sitio web']
    tabla.add_row([
        usuario['id'],
        usuario['name'],
        usuario['username'],
        usuario['email'],
        usuario['phone'],
        usuario['website']
    ])
    print(tabla)

    direccion = usuario['address']
    print('Dirección:')
    print(f"  Calle: {direccion['street']}, {direccion['suite']}")
    print(f"  Ciudad: {direccion['city']}")
    print(f"  Código postal: {direccion['zipcode']}")
    print(f"  Coordenadas: lat {direccion['geo']['lat']}, lng {direccion['geo']['lng']}")

    empresa = usuario['company']
    print('Empresa:')
    print(f"  Nombre: {empresa['name']}")
    print(f"  Lema: {empresa['catchPhrase']}")
    print(f"  Servicio: {empresa['bs']}")


def obtener_usuarios():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_usuarios = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_usuarios = get_users(tabla_usuarios)

    if len(tabla_usuarios.rows) > 0:
        print(tabla_usuarios)


def obtener_usuario_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_usuario = _solicitar_id_usuario()
    usuario = get_user_by_id(id_usuario)
    if usuario is None:
        return

    _mostrar_usuario(usuario)


def crear_usuario():
    """Solicita los datos requeridos y crea un usuario."""
    nombre, username, email, telefono, sitio, address, company = _solicitar_datos_usuario()

    post_users(nombre, username, email, telefono, sitio, address, company)


def actualizar_usuario():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_usuario = _solicitar_id_usuario()
    nombre, username, email, telefono, sitio, address, company = _solicitar_datos_usuario()

    update_user(id_usuario, nombre, username, email, telefono, sitio, address, company)


def eliminar_usuario():
    """Solicita el ID de un usuario y lo elimina."""
    id_usuario = _solicitar_id_usuario()
    delete_user(id_usuario)