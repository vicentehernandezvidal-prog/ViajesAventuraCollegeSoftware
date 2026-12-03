from entidades.solicitud_viaje import SolicitudViaje
from entidades.usuario import Usuario


class Cliente(Usuario):

  def __init__(
      self,
      id_usuario,
      rut,
      primer_nombre,
      primer_apellido,
      nombre,
      correo,
      password_hash,
      cliente_id=None,
  ):
    super().__init__(
        id_usuario,
        rut,
        primer_nombre,
        primer_apellido,
        nombre,
        correo,
        password_hash,
    )
    self.__cliente_id = cliente_id

  def get_cliente_id(self):
    return self.__cliente_id

  def solicitar_viaje(self):
    return SolicitudViaje(None, self.__cliente_id)