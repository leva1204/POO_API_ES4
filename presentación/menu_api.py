"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentación.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)

# Funciones de cada grupo, en el mismo orden que METODOS.
OPERACIONES = {
    "posts": (
        obtener_posts,
        obtener_post_por_id,
        crear_post,
        actualizar_post,
        eliminar_post,
    ),
    "comments": (
        obtener_comments,
        obtener_comment_por_id,
        crear_comment,
        actualizar_comment,
        eliminar_comment,
    ),
    "albums": (
        obtener_albums,
        obtener_album_por_id,
        crear_album,
        actualizar_album,
        eliminar_album,
    ),
    "photos": (
        obtener_photos,
        obtener_photo_por_id,
        crear_photo,
        actualizar_photo,
        eliminar_photo,
    ),
    "todos": (
        obtener_todos,
        obtener_todo_por_id,
        crear_todo,
        actualizar_todo,
        eliminar_todo,
    ),
    "users": (
        obtener_users,
        obtener_user_por_id,
        crear_user,
        actualizar_user,
        eliminar_user,
    ),
}

METODOS = ("GET (todos)", "GET por ID", "POST", "PUT", "DELETE")


def menu_grupo(grupo):
    """Solicita y ejecuta operaciones CRUD para el grupo indicado."""
    acciones = {
        str(numero): (metodo, funcion)
        for numero, (metodo, funcion)
        in enumerate(zip(METODOS, OPERACIONES[grupo]), start=1)
    }

    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_principal():
    """Muestra los grupos de datos y abre el submenú seleccionado."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("7. Salir")

        seleccion = input("Seleccione el grupo de datos [1-7]: ").strip()
        if seleccion == "7":
            print("Hasta pronto.")
            return
        if seleccion in grupos:
            menu_grupo(grupos[seleccion])
        else:
            print("Opción no válida. Intente nuevamente.")
