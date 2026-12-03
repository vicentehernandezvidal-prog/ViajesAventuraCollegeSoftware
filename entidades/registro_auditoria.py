
# nota para vicho: aqui igualmente añadi la clase de registro de auditoria solo porsiacaso aunque nose si quieras igualmente quitarla ya que en el diagrama de BD decidiste eliminarlo
# me avisas si quieres que la elimine y la elimino, pero por si acaso la deje
class RegistroAuditoria:

  def __init__(
      self,
      auditoria_id,
      administrador_id,
      fecha_hora,
      accion,
      detalle,
      resultado,
  ):
    self.__auditoria_id = auditoria_id
    self.__administrador_id = administrador_id
    self.__fecha_hora = fecha_hora
    self.__accion = accion
    self.__detalle = detalle
    self.__resultado = resultado

  def get_auditoria_id(self):
    return self.__auditoria_id

  def get_administrador_id(self):
    return self.__administrador_id

  def get_fecha_hora(self):
    return self.__fecha_hora

  def get_accion(self):
    return self.__accion

  def get_detalle(self):
    return self.__detalle

  def get_resultado(self):
    return self.__resultado