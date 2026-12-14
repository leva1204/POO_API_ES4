"""Interfaz de usuario para las operaciones disponibles sobre users."""

from negocio import (
    get_users,
    get_user_by_id,
    post_user,
    update_user,
    delete_user,
    llenar_tabla_users
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto,
    solicitar_email,
    solicitar_coordenada
)


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    return solicitar_id('Ingrese ID del usuario', 10)


def _solicitar_direccion():
    """Solicita los datos del objeto anidado address."""
    print('--- Dirección ---')
    return {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Departamento u oficina: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: '),
        'geo': {
            'lat': solicitar_coordenada('Latitud', 90),
            'lng': solicitar_coordenada('Longitud', 180)
        }
    }


def _solicitar_empresa():
    """Solicita los datos del objeto anidado company."""
    print('--- Empresa ---')
    return {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan: '),
        'bs': solicitar_texto('Rubro o actividad: ')
    }


def _solicitar_datos_user():
    """Solicita los campos necesarios para crear o actualizar."""
    name = solicitar_texto('Nombre completo: ')
    username = solicitar_texto('Nombre de usuario: ')
    email = solicitar_email('Email: ')
    address = _solicitar_direccion()
    phone = solicitar_texto('Teléfono: ')
    website = solicitar_texto('Sitio web: ')
    company = _solicitar_empresa()
    return name, username, email, address, phone, website, company


def obtener_users():
    """Consulta los usuarios y los muestra en una tabla."""
    mostrar_tabla(get_users(crear_tabla()))


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    user = get_user_by_id(_solicitar_id_user())
    if user is not None:
        mostrar_tabla(llenar_tabla_users(crear_tabla(), [user]))


def crear_user():
    """Solicita los datos y crea un usuario."""
    post_user(*_solicitar_datos_user())


def actualizar_user():
    """Solicita el ID y los nuevos datos para actualizar un usuario."""
    user_id = _solicitar_id_user()
    update_user(user_id, *_solicitar_datos_user())


def eliminar_user():
    """Solicita un ID y elimina un usuario."""
    delete_user(_solicitar_id_user())
