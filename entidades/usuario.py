from entidades.clase_abstracta import ClaseAbstracta
from entidades.persona import Persona


class Usuario(Persona, ClaseAbstracta):

  def __init__(
      self,
      id_usuario, rut, primer_nombre, primer_apellido, nombre, correo, password_hash,
  ):
    super().__init__(rut, primer_nombre, primer_apellido)
    self.__id = id_usuario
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
    return self.__password_hash == password