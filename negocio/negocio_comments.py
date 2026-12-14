"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import comments_url
from negocio.peticiones import enviar_peticion


def llenar_tabla_comments(tabla, comments):
    """Carga los comentarios recibidos en la tabla y la devuelve."""
    tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
    tabla.max_width = {'Nombre': 25, 'Email': 30, 'Contenido': 50}

    for comment in comments:
        tabla.add_row([
            comment['id'], comment['postId'], comment['name'],
            comment['email'], comment['body']
        ])

    return tabla


def get_comments(tabla):
    """Consulta todos los comentarios y los carga en la tabla."""
    comments = enviar_peticion('GET', comments_url)

    if comments:
        llenar_tabla_comments(tabla, comments)
    elif comments is not None:
        print('La API no devolvió comentarios.')
    else:
        print('No se pudieron obtener los comentarios.')

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene un comentario por su ID. Devuelve None si no es posible."""
    comment = enviar_peticion('GET', f'{comments_url}/{comment_id}')

    if not comment:
        print(f'No se pudo obtener el comentario {comment_id}.')
        return None

    return comment


def post_comment(post_id, name, email, body):
    """Crea un comentario de prueba."""
    datos = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    creado = enviar_peticion('POST', comments_url, datos)

    if creado is None:
        print('No se pudo crear el comentario.')
        return

    print('Comentario creado con éxito:')
    print(formatear_json(creado))


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza todos los datos de un comentario."""
    datos = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    actualizado = enviar_peticion('PUT', f'{comments_url}/{comment_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar el comentario.')
        return

    print('Comentario actualizado con éxito:')
    print(formatear_json(actualizado))


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    if enviar_peticion('DELETE', f'{comments_url}/{comment_id}') is None:
        print('No se pudo eliminar el comentario.')
        return

    print(f'Comentario {comment_id} eliminado con éxito.')
