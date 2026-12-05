import bcrypt
from entidades.cliente import Cliente
from repositorios.usuario_repository import UsuarioRepository

# Esta clase es la que se encarga de manejar los servicios relacionados con los usuarios, como el registro de clientes y el inicio de sesión.
class UsuarioService:

  def __init__(self):
    self.__usuario_repo = UsuarioRepository()

  def registrar_cliente(
      self, rut, primer_nombre, primer_apellido, correo, password
  ):
    nombre_completo = f"{primer_nombre} {primer_apellido}"
    password_bytes = password.encode("utf-8")
    sal = bcrypt.gensalt(rounds=12)
    password_hash = bcrypt.hashpw(password_bytes, sal).decode("utf-8")

    nuevo_cliente = Cliente(
        None,
        rut,
        primer_nombre,
        primer_apellido,
        nombre_completo,
        correo,
        password_hash,
        None,
    )

    if not nuevo_cliente.validar_rut():
      print("\n [ERROR] El RUT ingresado no es válido.")
      return False

    return self.__usuario_repo.registrar_cliente(nuevo_cliente)

  def iniciar_sesion(self, correo, password):
    admin = self.__usuario_repo.buscar_admin_por_correo(correo)
    if admin is not None:
      if admin.verificar_password(password):
        return admin, "admin"
      return None, None

    cliente = self.__usuario_repo.buscar_cliente_por_correo(correo)
    if cliente is not None:
      if cliente.verificar_password(password):
        return cliente, "cliente"
      return None, None

    return None, None