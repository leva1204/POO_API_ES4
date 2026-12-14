"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comment,
    update_comment,
    delete_comment,
    llenar_tabla_comments
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto,
    solicitar_email
)


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    return solicitar_id('Ingrese ID del comentario', 500)


def _solicitar_datos_comment():
    """Solicita los campos necesarios para crear o actualizar."""
    post_id = solicitar_id('Ingrese ID de la publicación', 100)
    name = solicitar_texto('Nombre del comentario: ')
    email = solicitar_email('Email del autor: ')
    body = solicitar_texto('Contenido del comentario: ')
    return post_id, name, email, body


def obtener_comments():
    """Consulta los comentarios y los muestra en una tabla."""
    mostrar_tabla(get_comments(crear_tabla()))


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    comment = get_comment_by_id(_solicitar_id_comment())
    if comment is not None:
        mostrar_tabla(llenar_tabla_comments(crear_tabla(), [comment]))


def crear_comment():
    """Solicita los datos y crea un comentario."""
    post_comment(*_solicitar_datos_comment())


def actualizar_comment():
    """Solicita el ID y los nuevos datos para actualizar un comentario."""
    comment_id = _solicitar_id_comment()
    update_comment(comment_id, *_solicitar_datos_comment())


def eliminar_comment():
    """Solicita un ID y elimina un comentario."""
    delete_comment(_solicitar_id_comment())
