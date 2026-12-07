from servicios.catalogo_de_servicio import CatalogoService
from servicios.solicitud_de_servicio import SolicitudService

# Esta clase maneja el menu y las acciones disponibles para un cliente logueado
class MenuCliente:

  def __init__(self, cliente):
    # Guarda los datos del cliente actual y conecta con los servicios de catalogo y solicitudes
    self.__cliente = cliente
    self.__catalogo_service = CatalogoService()
    self.__solicitud_service = SolicitudService()

  def mostrar(self):
    # Mantiene el menu visible hasta que el cliente decida cerrar sesion (opcion 0)
    while True:
      print("\n========================================")
      print(f" MENÚ CLIENTE - {self.__cliente.get_nombre()}") #aqui se muestra el nombre del cliente que inicio sesion para que se vea mas profesional jeje
      print("========================================")
      print(" 1. Ver paquetes turísticos disponibles")
      print(" 2. Ver destinos disponibles")
      print(" 3. Solicitar viaje por paquete")
      print(" 4. Solicitar viaje personalizado por destinos")
      print(" 5. Ver mis solicitudes de viaje")
      print(" 0. Cerrar sesión")
      print("========================================")

      opcion = input(" Selecciona una opción: ").strip()
        #aqui estan las opciones del menu de cliente
      if opcion == "1":
        self.__ver_paquetes()
      elif opcion == "2":
        self.__ver_destinos()
      elif opcion == "3":
        self.__reservar_paquete()
      elif opcion == "4":
        self.__reservar_destinos()
      elif opcion == "5":
        self.__ver_mis_solicitudes()
      elif opcion == "0":
        print("\n Cerrando sesión...")
        break
      else:
        print("\n [ERROR] Opción no válida.")
 # aqui estan todas las funciones (DEF) que se llaman para cada opcion del menu
  def __ver_paquetes(self):
    # Lista los paquetes turisticos activos que el cliente puede reservar
    print("\n--- PAQUETES DISPONIBLES ---")
    paquetes = self.__catalogo_service.listar_paquetes_disponibles()
    if not paquetes:
      print(" No hay paquetes disponibles por el momento.")
      return
    for p in paquetes:
      destinos = p[7] if p[7] else "Sin destinos"
      print(
          f" ID: {p[0]} | {p[1]} - ${p[5]:,.0f} ({p[3]} a {p[4]}) | Incluye:"
          f" {destinos}"
      )

  def __ver_destinos(self):
    # Lista todos los destinos individuales con su costo base
    print("\n--- DESTINOS DISPONIBLES ---")
    destinos = self.__catalogo_service.listar_destinos()
    if not destinos:
      print(" No hay destinos registrados.")
      return
    for d in destinos:
      print(f" ID: {d[0]} | {d[1]} - ${d[3]:,.0f} ({d[2]})")

  def __reservar_paquete(self):
    # Muestra los paquetes, pide el ID elegido y registra la solicitud a nombre del cliente
    self.__ver_paquetes()
    print("\n--- SOLICITAR PAQUETE ---")
    try:
      paquete_id = int(input(" Ingresa el ID del paquete: ").strip())
      self.__solicitud_service.solicitar_por_paquete(
          self.__cliente.get_cliente_id(), paquete_id
      )
    except ValueError:
      print("\n [ERROR] El ID debe ser un número entero.")

  def __reservar_destinos(self):
    # Permite al cliente armar su propio viaje escribiendo varios IDs de destinos separados por coma
    self.__ver_destinos()
    print("\n--- ARMAR VIAJE POR DESTINOS ---")
    ids_texto = input(" IDs de destinos separados por coma (ej: 1,3): ").strip()
    ids_destinos = [
        int(x.strip()) for x in ids_texto.split(",") if x.strip().isdigit() #el .isdigit() es para que solo tome los numeros y no de error si el usuario escribe letras o simbolos
    ]
    self.__solicitud_service.solicitar_por_destinos(
        self.__cliente.get_cliente_id(), ids_destinos
    )

  def __ver_mis_solicitudes(self):
    # Consulta y muestra unicamente las reservas que pertenecen al cliente que inicio sesion
    print("\n--- MIS SOLICITUDES DE VIAJE ---")
    solicitudes = self.__solicitud_service.listar_solicitudes_cliente(
        self.__cliente.get_cliente_id()
    )
    if not solicitudes:
      print(" Aún no tienes solicitudes registradas.")
      return
    for s in solicitudes:
      print(
          f" Solicitud #{s[0]} | Fecha: {s[1]} | Estado: {s[2]} | Total:"
          f" ${s[3]:,.0f}"
      )