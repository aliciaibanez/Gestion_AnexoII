from django.core.exceptions import ValidationError
import re


def validar_dni(value):
    """
    Valida que el DNI tenga formato correcto y letra válida
    """
    value = value.upper().strip()

    # Formato: 8 números + 1 letra
    if not re.match(r'^\d{8}[A-Z]$', value):
        raise ValidationError("Formato de DNI inválido")

    letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    numero = int(value[:8])
    letra = value[8]

    if letras[numero % 23] != letra:
        raise ValidationError("La letra del DNI no es correcta")
