"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from negocio import (
    get_todos,
    get_todo_by_id,
    post_todo,
    update_todo,
    delete_todo,
    llenar_tabla_todos
)
from presentación.entradas import (
    solicitar_id,
    crear_tabla,
    mostrar_tabla,
    solicitar_texto,
    solicitar_booleano
)


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    return solicitar_id('Ingrese ID de la tarea', 200)


def _solicitar_datos_todo():
    """Solicita los campos necesarios para crear o actualizar."""
    user_id = solicitar_id('Ingrese ID de usuario', 10)
    title = solicitar_texto('Título de la tarea: ')
    completed = solicitar_booleano('¿Está completada? [s/n]: ')
    return user_id, title, completed


def obtener_todos():
    """Consulta las tareas y las muestra en una tabla."""
    mostrar_tabla(get_todos(crear_tabla()))


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    todo = get_todo_by_id(_solicitar_id_todo())
    if todo is not None:
        mostrar_tabla(llenar_tabla_todos(crear_tabla(), [todo]))


def crear_todo():
    """Solicita los datos y crea una tarea."""
    post_todo(*_solicitar_datos_todo())


def actualizar_todo():
    """Solicita el ID y los nuevos datos para actualizar una tarea."""
    todo_id = _solicitar_id_todo()
    update_todo(todo_id, *_solicitar_datos_todo())


def eliminar_todo():
    """Solicita un ID y elimina una tarea."""
    delete_todo(_solicitar_id_todo())
