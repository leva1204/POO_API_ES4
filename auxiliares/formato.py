"""Funciones auxiliares para dar formato a los datos mostrados."""

import json


def formatear_json(datos):
    """Devuelve los datos como JSON indentado y legible."""
    return json.dumps(datos, indent=4, ensure_ascii=False)
