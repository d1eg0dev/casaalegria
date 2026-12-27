# -*- coding: utf-8 -*-
"""Datos del sitio que faltan por confirmar con el cliente.

Mientras un dato esté vacío, el sitio NO muestra ese enlace: es mejor que
no aparezca WhatsApp a que lleve al número de otra casa. Al llenarlo y
correr `python3 tools/construye.py`, aparece en todas las páginas.
"""
# Dirección donde vive el sitio hoy. Cambiar al dominio propio al publicarlo.
SITIO = "https://d1eg0dev.github.io/casaalegria"
# True mientras lo revisa el cliente: pide a los buscadores no indexarlo.
EN_REVISION = True

WHATSAPP = ""       # sólo dígitos, con lada de país. Ej. 5213150000000
INSTAGRAM = ""      # usuario, sin arroba
FORM_CORREO = ""    # quien recibe las solicitudes (administrador)
FORM_COPIA = ""     # copia para el dueño
