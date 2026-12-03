class Destino:

  def __init__(self, destino_id, nombre, descripcion, costo_base):
    self.__destino_id = destino_id
    self.__nombre = nombre
    self.__descripcion = descripcion
    self.__costo_base = costo_base

  def get_destino_id(self):
    return self.__destino_id

  def get_nombre(self):
    return self.__nombre

  def get_descripcion(self):
    return self.__descripcion

  def get_costo_base(self):
    return self.__costo_base