"""Operaciones de negocio para comunicarse con JSONPlaceholder."""

from negocio.negocio_posts import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post,
    llenar_tabla_posts
)
from negocio.negocio_comments import (
    get_comments,
    get_comment_by_id,
    post_comment,
    update_comment,
    delete_comment,
    llenar_tabla_comments
)
from negocio.negocio_albums import (
    get_albums,
    get_album_by_id,
    post_album,
    update_album,
    delete_album,
    llenar_tabla_albums
)
from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo,
    llenar_tabla_photos
)
from negocio.negocio_todos import (
    get_todos,
    get_todo_by_id,
    post_todo,
    update_todo,
    delete_todo,
    llenar_tabla_todos
)
from negocio.negocio_users import (
    get_users,
    get_user_by_id,
    post_user,
    update_user,
    delete_user,
    llenar_tabla_users
)
