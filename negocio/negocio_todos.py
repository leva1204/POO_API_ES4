"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import todos_url
from negocio.peticiones import enviar_peticion


def llenar_tabla_todos(tabla, todos):
    """Carga las tareas recibidas en la tabla y la devuelve."""
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.max_width = {'Título': 70}

    for todo in todos:
        tabla.add_row([
            todo['id'], todo['userId'], todo['title'],
            'Sí' if todo['completed'] else 'No'
        ])

    return tabla


def get_todos(tabla):
    """Consulta todas las tareas y las carga en la tabla."""
    todos = enviar_peticion('GET', todos_url)

    if todos:
        llenar_tabla_todos(tabla, todos)
    elif todos is not None:
        print('La API no devolvió tareas.')
    else:
        print('No se pudieron obtener las tareas.')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene una tarea por su ID. Devuelve None si no es posible."""
    todo = enviar_peticion('GET', f'{todos_url}/{todo_id}')

    if not todo:
        print(f'No se pudo obtener la tarea {todo_id}.')
        return None

    return todo


def post_todo(user_id, title, completed):
    """Crea una tarea de prueba."""
    datos = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    creado = enviar_peticion('POST', todos_url, datos)

    if creado is None:
        print('No se pudo crear la tarea.')
        return

    print('Tarea creada con éxito:')
    print(formatear_json(creado))


def update_todo(todo_id, user_id, title, completed):
    """Actualiza todas los datos de una tarea."""
    datos = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    actualizado = enviar_peticion('PUT', f'{todos_url}/{todo_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar la tarea.')
        return

    print('Tarea actualizada con éxito:')
    print(formatear_json(actualizado))


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    if enviar_peticion('DELETE', f'{todos_url}/{todo_id}') is None:
        print('No se pudo eliminar la tarea.')
        return

    print(f'Tarea {todo_id} eliminada con éxito.')
