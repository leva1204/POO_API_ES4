"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import posts_url
from negocio.peticiones import enviar_peticion


def llenar_tabla_posts(tabla, posts):
    """Carga las publicaciones recibidas en la tabla y la devuelve."""
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = {'Título': 30, 'Contenido': 60}

    for post in posts:
        tabla.add_row([
            post['id'], post['userId'], post['title'], post['body']
        ])

    return tabla


def get_posts(tabla):
    """Consulta todas las publicaciones y las carga en la tabla."""
    posts = enviar_peticion('GET', posts_url)

    if posts:
        llenar_tabla_posts(tabla, posts)
    elif posts is not None:
        print('La API no devolvió publicaciones.')
    else:
        print('No se pudieron obtener las publicaciones.')

    return tabla


def get_post_by_id(post_id):
    """Obtiene una publicación por su ID. Devuelve None si no es posible."""
    post = enviar_peticion('GET', f'{posts_url}/{post_id}')

    if not post:
        print(f'No se pudo obtener la publicación {post_id}.')
        return None

    return post


def post_posts(user_id, title, body):
    """Crea una publicación de prueba."""
    datos = {
        'userId': user_id,
        'title': title,
        'body': body
    }
    creado = enviar_peticion('POST', posts_url, datos)

    if creado is None:
        print('No se pudo crear la publicación.')
        return

    print('Publicación creada con éxito:')
    print(formatear_json(creado))


def update_post(post_id, user_id, title, body):
    """Actualiza todas los datos de una publicación."""
    datos = {
        'userId': user_id,
        'title': title,
        'body': body
    }
    actualizado = enviar_peticion('PUT', f'{posts_url}/{post_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar la publicación.')
        return

    print('Publicación actualizada con éxito:')
    print(formatear_json(actualizado))


def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    if enviar_peticion('DELETE', f'{posts_url}/{post_id}') is None:
        print('No se pudo eliminar la publicación.')
        return

    print(f'Publicación {post_id} eliminada con éxito.')
