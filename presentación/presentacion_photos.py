"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo,
    llenar_tabla_photos
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto,
    solicitar_url
)


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    return solicitar_id('Ingrese ID de la foto', 5000)


def _solicitar_datos_photo():
    """Solicita los campos necesarios para crear o actualizar."""
    album_id = solicitar_id('Ingrese ID del álbum', 100)
    title = solicitar_texto('Título de la foto: ')
    url = solicitar_url('URL de la foto: ')
    thumbnail_url = solicitar_url('URL de la miniatura: ')
    return album_id, title, url, thumbnail_url


def obtener_photos():
    """Consulta las fotos y las muestra en una tabla."""
    mostrar_tabla(get_photos(crear_tabla()))


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    photo = get_photo_by_id(_solicitar_id_photo())
    if photo is not None:
        mostrar_tabla(llenar_tabla_photos(crear_tabla(), [photo]))


def crear_photo():
    """Solicita los datos y crea una foto."""
    post_photo(*_solicitar_datos_photo())


def actualizar_photo():
    """Solicita el ID y los nuevos datos para actualizar una foto."""
    photo_id = _solicitar_id_photo()
    update_photo(photo_id, *_solicitar_datos_photo())


def eliminar_photo():
    """Solicita un ID y elimina una foto."""
    delete_photo(_solicitar_id_photo())
