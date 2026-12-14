"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from auxiliares.formato import formatear_json
from auxiliares.urls import users_url
from negocio.peticiones import enviar_peticion


def _formatear_direccion(address):
    """Convierte el objeto anidado address en texto de varias líneas."""
    geo = address['geo']
    return (
        f"{address['street']}, {address['suite']}\n"
        f"{address['city']} ({address['zipcode']})\n"
        f"Lat: {geo['lat']} / Lng: {geo['lng']}"
    )


def _formatear_empresa(company):
    """Convierte el objeto anidado company en texto de varias líneas."""
    return f"{company['name']}\n{company['catchPhrase']}\n{company['bs']}"


def llenar_tabla_users(tabla, users):
    """Carga los usuarios recibidos en la tabla y la devuelve."""
    tabla.field_names = [
        'Id', 'Nombre', 'Usuario', 'Email', 'Dirección',
        'Teléfono', 'Sitio web', 'Empresa'
    ]
    tabla.max_width = {
        'Nombre': 18, 'Usuario': 15, 'Email': 25, 'Dirección': 25,
        'Teléfono': 22, 'Sitio web': 15, 'Empresa': 25
    }

    for user in users:
        tabla.add_row([
            user['id'], user['name'], user['username'], user['email'],
            _formatear_direccion(user['address']), user['phone'],
            user['website'], _formatear_empresa(user['company'])
        ])

    return tabla


def get_users(tabla):
    """Consulta todos los usuarios y los carga en la tabla."""
    users = enviar_peticion('GET', users_url)

    if users:
        llenar_tabla_users(tabla, users)
    elif users is not None:
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    """Obtiene un usuario por su ID. Devuelve None si no es posible."""
    user = enviar_peticion('GET', f'{users_url}/{user_id}')

    if not user:
        print(f'No se pudo obtener el usuario {user_id}.')
        return None

    return user


def post_user(name, username, email, address, phone, website, company):
    """Crea un usuario de prueba."""
    datos = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    creado = enviar_peticion('POST', users_url, datos)

    if creado is None:
        print('No se pudo crear el usuario.')
        return

    print('Usuario creado con éxito:')
    print(formatear_json(creado))


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza todos los datos de un usuario."""
    datos = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    actualizado = enviar_peticion('PUT', f'{users_url}/{user_id}', datos)

    if actualizado is None:
        print('No se pudo actualizar el usuario.')
        return

    print('Usuario actualizado con éxito:')
    print(formatear_json(actualizado))


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    if enviar_peticion('DELETE', f'{users_url}/{user_id}') is None:
        print('No se pudo eliminar el usuario.')
        return

    print(f'Usuario {user_id} eliminado con éxito.')
