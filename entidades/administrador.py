from entidades.usuario import Usuario


class Administrador(Usuario):

  def __init__(
      self,
      id_usuario,
      rut,
      primer_nombre,
      primer_apellido,
      nombre,
      correo,
      password_hash,
      administrador_id=None,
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
    self.__administrador_id = administrador_id

  def get_administrador_id(self):
    return self.__administrador_id

  def gestionar_catalogo(self):
    print(f"\nAdministrador {self.get_nombre()} gestionando el catálogo...")