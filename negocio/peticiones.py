"""Envío de solicitudes HTTP y validación de sus respuestas."""

import requests

TIEMPO_ESPERA = 15


def enviar_peticion(metodo, url, datos=None):
    """Envía una solicitud y devuelve el JSON recibido, o None si falla.

    Una respuesta exitosa sin contenido se devuelve como diccionario vacío.
    """
    try:
        respuesta = requests.request(
            metodo, url, json=datos, timeout=TIEMPO_ESPERA
        )
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
        return None

    if not 200 <= respuesta.status_code < 300:
        print(f'La API respondió con el error HTTP {respuesta.status_code}.')
        return None

    if not respuesta.content:
        return {}

    try:
        return respuesta.json()
    except ValueError:
        print('La API devolvió una respuesta que no es JSON válido.')
        return None
