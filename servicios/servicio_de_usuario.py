from entidades.cliente import Cliente
from repositorios.usuario_repository import UsuarioRepository
from seguridad.password_service import PasswordService
from seguridad.validaciones import Validaciones


class UsuarioService:

  def __init__(self):
    self.__usuario_repo = UsuarioRepository()

  def registrar_cliente(
      self, rut, primer_nombre, primer_apellido, correo, password
  ):
    if not Validaciones.validar_texto(
        primer_nombre, 2, 50
    ) or not Validaciones.validar_texto(primer_apellido, 2, 50):
      print(
          "\n [ERROR] El nombre y apellido deben tener entre 2 y 50 caracteres."
      )
      return False

    try:
      correo_limpio = Validaciones.normalizar_correo(correo)
    except ValueError as error:
      print(f"\n [ERROR] {error}")
      return False

    if not Validaciones.validar_password(password):
      print("\n [ERROR] La contraseña debe tener entre 12 y 72 caracteres.")
      return False

    nombre_completo = f"{primer_nombre.strip()} {primer_apellido.strip()}"
    password_hash = PasswordService.generar_hash(password)

    nuevo_cliente = Cliente(
        None,
        rut.strip(),
        primer_nombre.strip(),
        primer_apellido.strip(),
        nombre_completo,
        correo_limpio,
        password_hash,
        None,
    )

    if not nuevo_cliente.validar_rut():
      print("\n [ERROR] El RUT ingresado no es válido.")
      return False

    return self.__usuario_repo.registrar_cliente(nuevo_cliente)

  def iniciar_sesion(self, correo, password):
    try:
      correo_limpio = Validaciones.normalizar_correo(correo)
    except ValueError:
      return None, None

    admin = self.__usuario_repo.buscar_admin_por_correo(correo_limpio)
    if admin is not None:
      if PasswordService.verificar(password, admin.get_password_hash()):
        return admin, "admin"
      return None, None

    cliente = self.__usuario_repo.buscar_cliente_por_correo(correo_limpio)
    if cliente is not None:
      if PasswordService.verificar(password, cliente.get_password_hash()):
        return cliente, "cliente"
      return None, None

    return None, None