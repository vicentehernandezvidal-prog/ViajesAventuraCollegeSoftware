
import bcrypt


class PasswordService:
    """
    Pipeee,  acá vamos a centralizar todo lo relacionado
    con las contraseñas para  no hacer  hashes
    directamente desde los servicios.
    """

    RONDAS = 12

    @staticmethod
    def generar_hash(password: str) -> str:
        # Primero revisamos que realmente tengamos una contraseña.
        if not isinstance(password, str) or not password:
            raise ValueError("La contraseña no puede estar vacía.")

        password_bytes = password.encode("utf-8")

        # bcrypt tiene un límite de 72 bytes, ojo con eso Pipe.
        if len(password_bytes) > 72:
            raise ValueError("La contraseña supera el límite permitido.")

        # bcrypt genera una sal aleatoria automáticamente.
        sal = bcrypt.gensalt(rounds=PasswordService.RONDAS)

        # Acá queda el hash final, no la contraseña original.
        password_hash = bcrypt.hashpw(password_bytes, sal)

        return password_hash.decode("utf-8")

    @staticmethod
    def verificar(password: str, password_hash: str) -> bool:
        # Si falta alguno de los dos datos, no hay nada que verificar.
        if not isinstance(password, str) or not isinstance(password_hash, str):
            return False

        if not password or not password_hash:
            return False

        try:
            password_bytes = password.encode("utf-8")
            hash_bytes = password_hash.encode("utf-8")

            # bcrypt compara internamente la contraseña con el hash.
            return bcrypt.checkpw(password_bytes, hash_bytes)

        except (ValueError, TypeError):
            # Si el hash está corrupto o tiene un formato inválido,
            # simplemente rechazamos la autenticación.
            return False
