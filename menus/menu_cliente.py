from servicios.catalogo_de_servicio import CatalogoService
from servicios.clima_service import ClimaService
from servicios.moneda_service import MonedaService
from servicios.solicitud_de_servicio import SolicitudService


# Esta clase maneja el flujo del cliente segun el diagrama BPMN (consulta paquetes con clima/divisa y reserva)
class MenuCliente:

  def __init__(self, cliente):
    # Conecta el menu del cliente con los servicios de catalogo, reservas y las 2 APIs
    self.__cliente = cliente
    self.__catalogo_service = CatalogoService()
    self.__solicitud_service = SolicitudService()
    self.__clima_service = ClimaService()
    self.__moneda_service = MonedaService()

  def mostrar(self):
    while True:
      print("\n========================================")
      print(f" MENÚ CLIENTE - {self.__cliente.get_nombre()}")
      print("========================================")
      print(" 1. Consultar paquetes disponibles (con clima y divisa)")
      print(" 2. Ver destinos disponibles")
      print(" 3. Solicitar viaje por paquete")
      print(" 4. Solicitar viaje personalizado por destinos")
      print(" 5. Ver mis solicitudes de viaje")
      print(" 0. Cerrar sesión")
      print("========================================")

      opcion = input(" Selecciona una opción: ").strip()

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

  def __ver_paquetes(self):
    # 1. Consulta los paquetes vigentes en la base de datos
    print("\n--- CONSULTANDO PAQUETES, CLIMA Y DIVISA ---")
    paquetes = self.__catalogo_service.listar_paquetes_disponibles()
    if not paquetes:
      print(" No hay paquetes disponibles por el momento.")
      return

    # 2. Consulta el valor del dolar en la API de Moneda
    monedas = self.__moneda_service.obtener_valores()
    valor_dolar = monedas["dolar"] if monedas else None

    # 3. Recorre cada paquete, consulta el clima de su primer destino y muestra todo junto
    for p in paquetes:
      precio_clp = float(p[5])
      destinos_texto = p[7] if p[7] else "Sin destinos"

      # Toma el nombre del primer destino del paquete para consultar su clima en la API
      primer_destino = destinos_texto.split(",")[0].strip()
      clima = (
          self.__clima_service.obtener_clima(primer_destino)
          if primer_destino != "Sin destinos"
          else None
      )

      texto_clima = (
          f"{clima['temperatura']}°C (Viento {clima['viento']} km/h)"
          if clima
          else "Clima no disponible"
      )
      texto_usd = (
          f" | Ref: ${precio_clp / valor_dolar:,.2f} USD"
          if valor_dolar
          else ""
      )

      print(f"\n ID: {p[0]} | {p[1]} ({p[3]} al {p[4]})")
      print(f"   Destinos: {destinos_texto}")
      print(f"   Precio:   ${precio_clp:,.0f} CLP{texto_usd}")
      print(f"   Clima ({primer_destino}): {texto_clima}")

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
    # Muestra los paquetes con clima/divisa, verifica disponibilidad y emite comprobante
    self.__ver_paquetes()
    print("\n--- SOLICITAR PAQUETE ---")
    try:
      paquete_id = int(input(" Ingresa el ID del paquete: ").strip())
      exito = self.__solicitud_service.solicitar_por_paquete(
          self.__cliente.get_cliente_id(), paquete_id
      )
      if exito:
        print("\n========================================")
        print("       COMPROBANTE DE RESERVA           ")
        print("========================================")
        print(f" Cliente:    {self.__cliente.get_nombre()}")
        print(f" RUT:        {self.__cliente.get_rut()}")
        print(f" Paquete ID: {paquete_id}")
        print(" Estado:     PENDIENTE / CONFIRMADA")
        print("========================================")
    except ValueError:
      print("\n [ERROR] El ID debe ser un número entero.")

  def __reservar_destinos(self):
    # Permite al cliente armar su propio viaje escribiendo varios IDs de destinos separados por coma
    self.__ver_destinos()
    print("\n--- ARMAR VIAJE POR DESTINOS ---")
    ids_texto = input(" IDs de destinos separados por coma (ej: 1,3): ").strip()
    ids_destinos = [
        int(x.strip()) for x in ids_texto.split(",") if x.strip().isdigit()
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