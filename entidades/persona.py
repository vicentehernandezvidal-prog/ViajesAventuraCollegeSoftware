from entidades.clase_abstracta import ClaseAbstracta


class Persona(ClaseAbstracta):

  def __init__(self, rut, primer_nombre, primer_apellido):
    super().__init__()
    self.__rut = rut
    self.__primer_nombre = primer_nombre
    self.__primer_apellido = primer_apellido

  def get_rut(self):
    return self.__rut

  def get_primer_nombre(self):
    return self.__primer_nombre

  def get_primer_apellido(self):
    return self.__primer_apellido

  def validar_rut(self):
    if len(self.__rut) >= 8 and "-" in self.__rut:
      return True
    return False


