class SolicitudViaje:

  def __init__(
      self,
      solicitud_id,
      cliente_id,
      fecha_solicitud=None,
      estado="PENDIENTE",
      total=0.0,
  ):
    self.__solicitud_id = solicitud_id
    self.__cliente_id = cliente_id
    self.__fecha_solicitud = fecha_solicitud
    self.__estado = estado
    self.__total = total
    self.__paquetes = []
    self.__destinos = []

  def get_solicitud_id(self):
    return self.__solicitud_id

  def get_cliente_id(self):
    return self.__cliente_id

  def get_fecha_solicitud(self):
    return self.__fecha_solicitud

  def get_estado(self):
    return self.__estado

  def get_total(self):
    return self.__total

  def get_paquetes(self):
    return self.__paquetes

  def get_destinos(self):
    return self.__destinos

  def agregar_paquete(self, paquete):
    self.__paquetes.append(paquete)

  def agregar_destino(self, destino):
    self.__destinos.append(destino)

  def calcular_total(self):
    suma = 0.0
    for paquete in self.__paquetes:
      
      suma += float(paquete.get_precio())

    for destino in self.__destinos:
      
      suma += float(destino.get_costo_base())
    self.__total = suma

    return self.__total

  def confirmar(self):
    self.__estado = "CONFIRMADA"