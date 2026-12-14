"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from negocio import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post,
    llenar_tabla_posts
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto
)


def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    return solicitar_id('Ingrese ID de la publicación', 100)


def _solicitar_datos_post():
    """Solicita los campos necesarios para crear o actualizar."""
    user_id = solicitar_id('Ingrese ID de usuario', 10)
    title = solicitar_texto('Título de la publicación: ')
    body = solicitar_texto('Contenido de la publicación: ')
    return user_id, title, body


def obtener_posts():
    """Consulta las publicaciones y las muestra en una tabla."""
    mostrar_tabla(get_posts(crear_tabla()))


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    post = get_post_by_id(_solicitar_id_post())
    if post is not None:
        mostrar_tabla(llenar_tabla_posts(crear_tabla(), [post]))


def crear_post():
    """Solicita los datos y crea una publicación."""
    post_posts(*_solicitar_datos_post())


def actualizar_post():
    """Solicita el ID y los nuevos datos para actualizar una publicación."""
    post_id = _solicitar_id_post()
    update_post(post_id, *_solicitar_datos_post())


def eliminar_post():
    """Solicita un ID y elimina una publicación."""
    delete_post(_solicitar_id_post())
