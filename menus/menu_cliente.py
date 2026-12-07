from servicios.servicio_api import ApiService
from servicios.catalogo_de_servicio import CatalogoService
from servicios.solicitud_de_servicio import SolicitudService


# Esta clase maneja el flujo del cliente segun el diagrama BPMN (consulta paquetes con clima/divisa y reserva)
class MenuCliente:

  def __init__(self, cliente):
    self.__cliente = cliente
    self.__catalogo_service = CatalogoService()
    self.__solicitud_service = SolicitudService()
    self.__api_service = ApiService()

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

    # 2. Consulta el valor del dolar en cl.dolarapi.com
    valor_dolar = self.__api_service.obtener_tipo_cambio("usd")

    # 3. Muestra cada paquete junto con su valor en USD y el clima desde api.boostr.cl
    for p in paquetes:
      precio_clp = float(p[5])
      destinos_texto = p[7] if p[7] else "Santiago"
      primer_destino = destinos_texto.split(",")[0].strip()

      clima = self.__api_service.obtener_clima_destino(primer_destino)

      if clima:
        texto_clima = (
            f"{clima['ciudad']}: {clima['condicion']},"
            f" {clima['temperatura']}°C (Humedad {clima['humedad']}%)"
        )
      else:
        texto_clima = "Clima no disponible"

      if valor_dolar and valor_dolar > 0:
        precio_usd = precio_clp / valor_dolar
        texto_usd = (
            f" | Ref: ${precio_usd:,.2f} USD (Dólar: ${valor_dolar:,.0f})"
        )
      else:
        texto_usd = ""

      print(f"\n ID: {p[0]} | {p[1]} ({p[3]} al {p[4]})")
      print(f"   Destinos: {destinos_texto}")
      print(f"   Precio:   ${precio_clp:,.0f} CLP{texto_usd}")
      print(f"   Clima:    {texto_clima}")

  def __ver_destinos(self):
    print("\n--- DESTINOS DISPONIBLES ---")
    destinos = self.__catalogo_service.listar_destinos()
    if not destinos:
      print(" No hay destinos registrados.")
      return
    for d in destinos:
      print(f" ID: {d[0]} | {d[1]} - ${d[3]:,.0f} ({d[2]})")

  def __reservar_paquete(self):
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