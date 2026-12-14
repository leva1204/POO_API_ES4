"""Solicitud y validación de los datos ingresados por el usuario."""

import re
from urllib.parse import urlparse

from prettytable import PrettyTable, HRuleStyle


def solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def solicitar_id(mensaje, maximo):
    """Solicita un ID entre 1 y el máximo indicado."""
    while True:
        valor = solicitar_entero(f'{mensaje} [1-{maximo}]: ')
        if 1 <= valor <= maximo:
            return valor
        print(f'El ID debe estar entre 1 y {maximo}.')


def solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')


def solicitar_email(mensaje):
    """Solicita un email con formato usuario@dominio.ext."""
    while True:
        email = input(mensaje).strip()
        if re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):
            return email
        print('Ingrese un email válido, por ejemplo: nombre@dominio.cl')


def solicitar_url(mensaje):
    """Solicita una URL que comience con http:// o https://."""
    while True:
        url = input(mensaje).strip()
        partes = urlparse(url)
        if partes.scheme in ('http', 'https') and partes.netloc and ' ' not in url:
            return url
        print('Ingrese una URL válida que comience con http:// o https://')


def solicitar_booleano(mensaje):
    """Solicita una respuesta s/n y la convierte a booleano."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print('Responda con "s" o "n".')


def solicitar_coordenada(mensaje, limite):
    """Solicita una coordenada entre -limite y +limite.

    Se devuelve como texto porque así la entrega la API.
    """
    while True:
        texto = input(f'{mensaje} [-{limite} a {limite}]: ').strip()
        try:
            if -limite <= float(texto) <= limite:
                return texto
        except ValueError:
            pass
        print('Ingrese una coordenada válida, por ejemplo: -33.45')


def crear_tabla():
    """Crea una tabla vacía con líneas entre filas."""
    return PrettyTable(hrules=HRuleStyle.ALL)


def mostrar_tabla(tabla):
    """Imprime la tabla solo si contiene filas."""
    if len(tabla.rows) > 0:
        print(tabla)
