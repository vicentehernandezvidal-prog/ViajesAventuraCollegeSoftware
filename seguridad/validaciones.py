
import re


class Validaciones:

    """
    Pipe, acá dejamos las validaciones comunes.
    La idea es no repetir el mismo código en cada servicio.
    """

    @staticmethod
    def validar_correo(correo: str) -> bool:
        if not isinstance(correo, str):
            return False

        correo = correo.strip()

        # Validación básica de estructura del correo.
        patron = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        return bool(re.fullmatch(patron, correo))

    @staticmethod
    def validar_password(password: str) -> bool:
        if not isinstance(password, str):
            return False

        # Exigimos al menos 12 caracteres.
        if len(password) < 12:
            return False

        # bcrypt admite hasta 72 bytes, no 72 caracteres.
        if len(password.encode("utf-8")) > 72:
            return False

        return True

    @staticmethod
    def validar_texto(texto: str, minimo=2, maximo=100) -> bool:
        if not isinstance(texto, str):
            return False

        texto = texto.strip()

        return minimo <= len(texto) <= maximo

    @staticmethod
    def normalizar_correo(correo: str) -> str:
        # Así evitamos diferencias por mayúsculas o espacios.
        if not isinstance(correo, str):
            raise ValueError("Correo inválido.")

        correo = correo.strip().lower()

        if not Validaciones.validar_correo(correo):
            raise ValueError("El formato del correo no es válido.")

        return correo
