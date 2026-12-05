from datetime import date
from entidades.destino import Destino
from entidades.paquete_turistico import PaqueteTuristico
from entidades.solicitud_viaje import SolicitudViaje
from repositorios.destino_repository import DestinoRepository
from repositorios.paquete_repository import PaqueteRepository
from repositorios.solicitud_viaje_repository import SolicitudViajeRepository


class SolicitudService:

  def __init__(self):
    self.__solicitud_repo = SolicitudViajeRepository()
    self.__paquete_repo = PaqueteRepository()
    self.__destino_repo = DestinoRepository()

  def solicitar_por_paquete(self, cliente_id, paquete_id):
    paquetes_bd = self.__paquete_repo.listar_disponibles()
    paquete_elegido = None

    for fila in paquetes_bd:
      if fila[0] == paquete_id:
        paquete_elegido = PaqueteTuristico(
            fila[0],
            fila[1],
            fila[2],
            str(fila[3]),
            str(fila[4]),
            float(fila[5]),
            bool(fila[6]),
            [],
        )
        break

    if paquete_elegido is None:
      print("\n [ERROR] El paquete seleccionado no existe o no está disponible.")
      return False

    fecha_hoy = str(date.today())
    solicitud = SolicitudViaje(
        None,
        cliente_id,
        fecha_hoy,
        "pendiente",
        paquete_elegido.get_precio(),
        [paquete_elegido],
        [],
    )
    return self.__solicitud_repo.crear(solicitud)

  def solicitar_por_destinos(self, cliente_id, ids_destinos):
    if not ids_destinos:
      print("\n [ERROR] Debes seleccionar al menos un destino.")
      return False

    destinos_bd = self.__destino_repo.listar()
    destinos_elegidos = []

    for fila in destinos_bd:
      if fila[0] in ids_destinos:
        destino = Destino(fila[0], fila[1], fila[2], float(fila[3]))
        destinos_elegidos.append(destino)

    if len(destinos_elegidos) == 0:
      print("\n [ERROR] Los destinos seleccionados no existen.")
      return False

    fecha_hoy = str(date.today())
    solicitud = SolicitudViaje(
        None, cliente_id, fecha_hoy, "pendiente", 0.0, [], destinos_elegidos
    )
    solicitud.calcular_total()
    return self.__solicitud_repo.crear(solicitud)

  def listar_solicitudes_cliente(self, cliente_id):
    return self.__solicitud_repo.listar_por_cliente(cliente_id)

  def listar_todas_solicitudes(self):
    return self.__solicitud_repo.listar_todas()