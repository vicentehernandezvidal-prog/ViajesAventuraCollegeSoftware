from menus.menu_admin import MenuAdmin
from menus.menu_cliente import MenuCliente
from servicios.servicio_de_usuario import UsuarioService
# Aquí importaremos tus clases o funciones de las APIs de clima y moneda


# Esta clase controla la pantalla inicial del sistema (iniciar sesion, registrarse, APIs o salir)
class MenuPrincipal:

  def __init__(self):
    # Conectamos el menu principal con el servicio encargado de validar usuarios y registros
    self.__usuario_service = UsuarioService()

  def iniciar(self):
    # Mantiene el programa corriendo en un ciclo hasta que el usuario elija salir (opcion 0)
    while True:
      print("\n========================================")
      print("      SISTEMA AGENCIA VIAJES AVENTURA   ")
      print("========================================")
      print(" 1. Iniciar sesión")
      print(" 2. Registrarse como cliente")
      print(" 3. Consultar clima")
      print(" 4. Consultar valor de moneda")
      print(" 0. Salir")
      print("========================================")

      opcion = input(" Selecciona una opción: ").strip()

      if opcion == "1":
        self.__login()
      elif opcion == "2":
        self.__registro()
      elif opcion == "3":
        self.__ver_clima()
      elif opcion == "4":
        self.__ver_moneda()
      elif opcion == "0":
        print("\n ¡Hasta pronto!")
        break
      else:
        print("\n [ERROR] Opción no válida.")

  def __login(self):
    # Pide correo y clave, verifica si existen en la base de datos y abre el menu segun el rol
    print("\n--- INICIAR SESIÓN ---")
    correo = input(" Correo: ").strip()
    password = input(" Contraseña: ").strip()

    usuario, rol = self.__usuario_service.iniciar_sesion(correo, password)

    if usuario is None:
      print("\n [ERROR] Correo o contraseña incorrectos.")
      return

    if rol == "admin":
      MenuAdmin(usuario).mostrar()
    elif rol == "cliente":
      MenuCliente(usuario).mostrar()

  def __registro(self):
    # Pide los datos personales del nuevo cliente y los manda al servicio para validarlos y guardarlos
    print("\n--- REGISTRO DE CLIENTE ---")
    rut = input(" RUT (ej: 12345678-9): ").strip()
    primer_nombre = input(" Primer nombre: ").strip()
    primer_apellido = input(" Primer apellido: ").strip()
    correo = input(" Correo electrónico: ").strip()
    password = input(" Contraseña (mínimo 12 caracteres): ").strip()

    self.__usuario_service.registrar_cliente(
        rut, primer_nombre, primer_apellido, correo, password
    )

  def __ver_clima(self):
    # Pide la ciudad o destino y muestra los datos que devuelve la API del clima
    print("\n--- CONSULTAR CLIMA ---")
    ciudad = input(" Ingresa la ciudad o destino: ").strip()
    # Aquí llamaremos a tu API de clima

  def __ver_moneda(self):
    # Muestra el listado o conversión de monedas desde tu API
    print("\n--- VALOR DE MONEDA ---")
    # Aquí llamaremos a tu API de moneda


# Punto de entrada principal: crea el menu inicial y lo arranca al ejecutar este archivo
if __name__ == "__main__":
  app = MenuPrincipal()
  app.iniciar()