"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import photos_url
from negocio.peticiones import enviar_peticion


def llenar_tabla_photos(tabla, photos):
    """Carga las fotos recibidas en la tabla y la devuelve."""
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
    tabla.max_width = {'Título': 30, 'URL': 45, 'URL miniatura': 45}

    for photo in photos:
        tabla.add_row([
            photo['id'], photo['albumId'], photo['title'],
            photo['url'], photo['thumbnailUrl']
        ])

    return tabla


def get_photos(tabla):
    """Consulta todas las fotos y las carga en la tabla."""
    photos = enviar_peticion('GET', photos_url)

    if photos:
        llenar_tabla_photos(tabla, photos)
    elif photos is not None:
        print('La API no devolvió fotos.')
    else:
        print('No se pudieron obtener las fotos.')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene una foto por su ID. Devuelve None si no es posible."""
    photo = enviar_peticion('GET', f'{photos_url}/{photo_id}')

    if not photo:
        print(f'No se pudo obtener la foto {photo_id}.')
        return None

    return photo


def post_photo(album_id, title, url, thumbnail_url):
    """Crea una foto de prueba."""
    datos = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    creado = enviar_peticion('POST', photos_url, datos)

    if creado is None:
        print('No se pudo crear la foto.')
        return

    print('Foto creada con éxito:')
    print(formatear_json(creado))


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza todas los datos de una foto."""
    datos = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    actualizado = enviar_peticion('PUT', f'{photos_url}/{photo_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar la foto.')
        return

    print('Foto actualizada con éxito:')
    print(formatear_json(actualizado))


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    if enviar_peticion('DELETE', f'{photos_url}/{photo_id}') is None:
        print('No se pudo eliminar la foto.')
        return

    print(f'Foto {photo_id} eliminada con éxito.')
