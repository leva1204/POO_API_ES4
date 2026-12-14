"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import albums_url
from negocio.peticiones import enviar_peticion


def llenar_tabla_albums(tabla, albums):
    """Carga los álbumes recibidos en la tabla y la devuelve."""
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.max_width = {'Título': 70}

    for album in albums:
        tabla.add_row([album['id'], album['userId'], album['title']])

    return tabla


def get_albums(tabla):
    """Consulta todos los álbumes y los carga en la tabla."""
    albums = enviar_peticion('GET', albums_url)

    if albums:
        llenar_tabla_albums(tabla, albums)
    elif albums is not None:
        print('La API no devolvió álbumes.')
    else:
        print('No se pudieron obtener los álbumes.')

    return tabla


def get_album_by_id(album_id):
    """Obtiene un álbum por su ID. Devuelve None si no es posible."""
    album = enviar_peticion('GET', f'{albums_url}/{album_id}')

    if not album:
        print(f'No se pudo obtener el álbum {album_id}.')
        return None

    return album


def post_album(user_id, title):
    """Crea un álbum de prueba."""
    datos = {
        'userId': user_id,
        'title': title
    }
    creado = enviar_peticion('POST', albums_url, datos)

    if creado is None:
        print('No se pudo crear el álbum.')
        return

    print('Álbum creado con éxito:')
    print(formatear_json(creado))


def update_album(album_id, user_id, title):
    """Actualiza todos los datos de un álbum."""
    datos = {
        'userId': user_id,
        'title': title
    }
    actualizado = enviar_peticion('PUT', f'{albums_url}/{album_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar el álbum.')
        return

    print('Álbum actualizado con éxito:')
    print(formatear_json(actualizado))


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    if enviar_peticion('DELETE', f'{albums_url}/{album_id}') is None:
        print('No se pudo eliminar el álbum.')
        return

    print(f'Álbum {album_id} eliminado con éxito.')
