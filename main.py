"""Punto de entrada de la aplicación JSONPlaceholder."""

from presentación import menu_principal

try:
    menu_principal()
except (KeyboardInterrupt, EOFError):
    print('\nAplicación cerrada por el usuario.')
