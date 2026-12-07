from servicios.catalogo_de_servicio import CatalogoService
from servicios.solicitud_de_servicio import SolicitudService

# Esta clase maneja todas las opciones que ve el administrador en consola
class MenuAdmin:

  def __init__(self, admin):
    # Guarda los datos del administrador que inicio sesion y conecta con los servicios
    self.__admin = admin
    self.__catalogo_service = CatalogoService()
    self.__solicitud_service = SolicitudService()

  def mostrar(self):
    # Mantiene el menu activo en un ciclo hasta que el administrador elija cerrar sesion (opcion 0)
    while True:
      print("\n========================================")
      print(f" MENÚ ADMINISTRADOR - {self.__admin.get_nombre()}")#<--- aqui se muestra el nombre del administrador que inicio sesion para que se vea mas profesional jeje
      print("========================================")
      print(" 1. Crear destino")
      print(" 2. Listar destinos")
      print(" 3. Actualizar destino")
      print(" 4. Eliminar destino")
      print(" 5. Crear paquete turístico")
      print(" 6. Listar paquetes disponibles")
      print(" 7. Cambiar disponibilidad de paquete")
      print(" 8. Ver todas las solicitudes de viaje")
      print(" 0. Cerrar sesión")
      print("========================================")

      opcion = input(" Selecciona una opción: ").strip()

      # Ejecuta el metodo correspondiente segun el numero que escribio el usuario
      # aqui estan todos los metodos que se llaman para cada opcion del menu
      if opcion == "1":
        self.__crear_destino()
      elif opcion == "2":
        self.__listar_destinos()
      elif opcion == "3":
        self.__actualizar_destino()
      elif opcion == "4":
        self.__eliminar_destino()
      elif opcion == "5":
        self.__crear_paquete()
      elif opcion == "6":
        self.__listar_paquetes()
      elif opcion == "7":
        self.__cambiar_disponibilidad_paquete()
      elif opcion == "8":
        self.__listar_solicitudes()
      elif opcion == "0":
        print("\n Cerrando sesión de administrador...")
        break
      else:
        print("\n [ERROR] Opción no válida.")

# aqui estan todas las funciones (DEF) que se llaman para cada opcion del menu
#basicamente son el funcionamento del menu de administrador
  def __crear_destino(self):
    # Pide los datos por teclado y los manda al servicio para guardar el nuevo destino
    print("\n--- CREAR DESTINO ---")
    nombre = input(" Nombre del destino: ").strip()
    descripcion = input(" Descripción: ").strip()
    try:
      costo_base = float(input(" Costo base ($): ").strip())
      self.__catalogo_service.crear_destino(nombre, descripcion, costo_base)
    except ValueError:
      # Evita que el programa se caiga si escriben letras en vez de numeros en el precio
      print("\n [ERROR] El costo base debe ser un número válido.")

  def __listar_destinos(self):
    # Pide la lista de destinos al servicio y los imprime ordenados en pantalla
    print("\n--- LISTA DE DESTINOS ---")
    destinos = self.__catalogo_service.listar_destinos()
    if not destinos:
      print(" No hay destinos registrados.")
      return
    for d in destinos:
      print(f" ID: {d[0]} | {d[1]} - ${d[3]:,.0f} ({d[2]})")

  def __actualizar_destino(self):
    # Muestra los destinos actuales, pide el ID a editar y envia los datos nuevos
    self.__listar_destinos()
    print("\n--- ACTUALIZAR DESTINO ---")
    try:
      destino_id = int(input(" ID del destino a modificar: ").strip())
      nombre = input(" Nuevo nombre: ").strip()
      descripcion = input(" Nueva descripción: ").strip()
      costo_base = float(input(" Nuevo costo base ($): ").strip())
      self.__catalogo_service.actualizar_destino(
          destino_id, nombre, descripcion, costo_base
      )
    except ValueError:
      print("\n [ERROR] ID o costo inválido.")

  def __eliminar_destino(self):
    # Muestra los destinos y borra el que coincida con el ID ingresado
    self.__listar_destinos()
    print("\n--- ELIMINAR DESTINO ---")
    try:
      destino_id = int(input(" ID del destino a eliminar: ").strip())
      self.__catalogo_service.eliminar_destino(destino_id)
    except ValueError:
      print("\n [ERROR] El ID debe ser un número entero.")

  def __crear_paquete(self):
    # Pide los datos del paquete y convierte los IDs escritos con coma en una lista de numeros
    self.__listar_destinos()
    print("\n--- CREAR PAQUETE TURÍSTICO ---")
    nombre = input(" Nombre del paquete: ").strip()
    descripcion = input(" Descripción: ").strip()
    fecha_inicio = input(" Fecha inicio (YYYY-MM-DD): ").strip()
    fecha_fin = input(" Fecha fin (YYYY-MM-DD): ").strip()
    try:
      precio = float(input(" Precio total del paquete ($): ").strip())
      ids_texto = input(" IDs de destinos separados por coma (ej: 1,2): ").strip()
      ids_destinos = [
          int(x.strip()) for x in ids_texto.split(",") if x.strip().isdigit()
      ]
      self.__catalogo_service.crear_paquete(
          nombre, descripcion, fecha_inicio, fecha_fin, precio, ids_destinos
      )
    except ValueError:
      print("\n [ERROR] Precio o formato de IDs inválido.")

  def __listar_paquetes(self):
    # Muestra todos los paquetes disponibles junto con los destinos que incluye cada uno
    print("\n--- PAQUETES TURÍSTICOS DISPONIBLES ---")
    paquetes = self.__catalogo_service.listar_paquetes_disponibles()
    if not paquetes:
      print(" No hay paquetes disponibles.")
      return
    for p in paquetes:
      destinos = p[7] if p[7] else "Sin destinos asociados"
      print(
          f" ID: {p[0]} | {p[1]} | ${p[5]:,.0f} | {p[3]} al {p[4]} | Destinos:"
          f" {destinos}"
      )

  def __cambiar_disponibilidad_paquete(self):
    # Permite activar o desactivar un paquete escribiendo 's' o 'n'
    print("\n--- DISPONIBILIDAD DE PAQUETE ---")
    try:
      paquete_id = int(input(" ID del paquete: ").strip())
      estado = input(" ¿Disponible? (s/n): ").strip().lower()
      disponible = estado == "s"
      if self.__catalogo_service.cambiar_disponibilidad_paquete(
          paquete_id, disponible
      ):
        print("\n [OK] Disponibilidad actualizada.")
    except ValueError:
      print("\n [ERROR] El ID debe ser un número entero.")

  def __listar_solicitudes(self):
    # Muestra el historial general de todas las reservas hechas por los clientes
    print("\n--- TODAS LAS SOLICITUDES DE VIAJE ---")
    solicitudes = self.__solicitud_service.listar_todas_solicitudes()
    if not solicitudes:
      print(" No hay solicitudes registradas.")
      return
    for s in solicitudes:
      print(
          f" ID: {s[0]} | Cliente: {s[1]} ({s[2]}) | Fecha: {s[3]} | Estado:"
          f" {s[4]} | Total: ${s[5]:,.0f}"
      )