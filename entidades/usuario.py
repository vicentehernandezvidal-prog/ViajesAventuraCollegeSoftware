import bcrypt
from entidades.clase_abstracta import ClaseAbstracta
from entidades.persona import Persona


class Usuario(Persona, ClaseAbstracta):

  def __init__(
      self,
      id,
      rut,
      primer_nombre,
      primer_apellido,
      nombre,
      correo,
      password_hash,
  ):
    super().__init__(rut, primer_nombre, primer_apellido)
    self.__id = id
    self.__nombre = nombre
    self.__correo = correo
    self.__password_hash = password_hash

  def get_id(self):
    return self.__id

  def get_nombre(self):
    return self.__nombre

  def get_correo(self):
    return self.__correo

  def get_password_hash(self):
    return self.__password_hash

  def verificar_password(self, password):
    if not password or not self.__password_hash:
      return False
    password_bytes = password.encode("utf-8")
    hash_bytes = self.__password_hash.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hash_bytes)