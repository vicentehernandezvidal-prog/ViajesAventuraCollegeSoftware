class PaqueteTuristico:

  def __init__(
      self,
      paquete_id,
      nombre,
      descripcion,
      fecha_inicio,
      fecha_fin,
      precio,
      disponible=True,
      destinos=None,
  ):
    self.__paquete_id = paquete_id
    self.__nombre = nombre
    self.__descripcion = descripcion
    self.__fecha_inicio = fecha_inicio
    self.__fecha_fin = fecha_fin
    self.__precio = precio
    self.__disponible = bool(disponible)
    if destinos is None:
      self.__destinos = []
    else:
      self.__destinos = destinos

  def get_paquete_id(self):
    return self.__paquete_id

  def get_nombre(self):
    return self.__nombre

  def get_descripcion(self):
    return self.__descripcion

  def get_fecha_inicio(self):
    return self.__fecha_inicio

  def get_fecha_fin(self):
    return self.__fecha_fin

  def get_precio(self):
    return self.__precio

  def get_disponible(self):
    return self.__disponible

  def get_destinos(self):
    return self.__destinos

  def agregar_destino(self, destino):
    self.__destinos.append(destino)

  def calcular_costo_total(self):
    total = 0
    for destino in self.__destinos:
      total += destino.get_costo_base()
    return total

  def tiene_cupos(self):
    return bool(self.__disponible)