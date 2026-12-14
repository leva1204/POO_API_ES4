"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from negocio import (
    get_albums,
    get_album_by_id,
    post_album,
    update_album,
    delete_album,
    llenar_tabla_albums
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto
)


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    return solicitar_id('Ingrese ID del álbum', 100)


def _solicitar_datos_album():
    """Solicita los campos necesarios para crear o actualizar."""
    user_id = solicitar_id('Ingrese ID de usuario', 10)
    title = solicitar_texto('Título del álbum: ')
    return user_id, title


def obtener_albums():
    """Consulta los álbumes y los muestra en una tabla."""
    mostrar_tabla(get_albums(crear_tabla()))


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    album = get_album_by_id(_solicitar_id_album())
    if album is not None:
        mostrar_tabla(llenar_tabla_albums(crear_tabla(), [album]))


def crear_album():
    """Solicita los datos y crea un álbum."""
    post_album(*_solicitar_datos_album())


def actualizar_album():
    """Solicita el ID y los nuevos datos para actualizar un álbum."""
    album_id = _solicitar_id_album()
    update_album(album_id, *_solicitar_datos_album())


def eliminar_album():
    """Solicita un ID y elimina un álbum."""
    delete_album(_solicitar_id_album())
