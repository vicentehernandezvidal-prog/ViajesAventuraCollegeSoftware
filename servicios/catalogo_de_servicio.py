from entidades.destino import Destino
from entidades.paquete_turistico import PaqueteTuristico
from repositorios.destino_repository import DestinoRepository
from repositorios.paquete_repository import PaqueteRepository

# Esta clase se encarga de manejar los servicios relacionados con el catalogo de destinos y paquetes turisticos
class CatalogoService:

  def __init__(self):
    # Conectamos este servicio con los repositorios para poder guardar y leer datos en la base de datos
    self.__destino_repo = DestinoRepository()
    self.__paquete_repo = PaqueteRepository()

  def crear_destino(self, nombre, descripcion, costo_base):
    # Esta linea valida que el costo base sea mayor a 0; si no lo es, muestra un error y retorna False
    if costo_base <= 0:
      print("\n [ERROR] El costo base debe ser mayor a 0.")
      return False
    # Arma el objeto Destino con los datos recibidos y lo manda a guardar
    destino = Destino(None, nombre, descripcion, costo_base)
    return self.__destino_repo.crear(destino)

  def listar_destinos(self):
    # Pide al repositorio la lista completa de destinos guardados
    return self.__destino_repo.listar()

  def actualizar_destino(self, destino_id, nombre, descripcion, costo_base):
    if costo_base <= 0: # Valida que el nuevo costo base siga siendo mayor a 0
      print("\n [ERROR] El costo base debe ser mayor a 0.")
      return False
    destino = Destino(destino_id, nombre, descripcion, costo_base)
    return self.__destino_repo.actualizar(destino)

  def eliminar_destino(self, destino_id):
    # Manda a borrar el destino que coincida con el ID ingresado
    return self.__destino_repo.eliminar(destino_id)

  def crear_paquete(
      self, nombre, descripcion, fecha_inicio, fecha_fin, precio, ids_destinos
  ):
    # Revisa que el usuario haya elegido al menos un destino antes de seguir
    if not ids_destinos:
      print("\n [ERROR] El paquete debe incluir al menos un destino.")
      return False

    # Trae todos los destinos de la base de datos para buscar los que coincidan con los IDs elegidos
    destinos_bd = self.__destino_repo.listar()
    destinos_seleccionados = []

    for fila in destinos_bd:
      if fila[0] in ids_destinos:
        destino = Destino(fila[0], fila[1], fila[2], float(fila[3]))
        destinos_seleccionados.append(destino)

    # Si ninguno de los IDs existia en la base de datos, detiene el proceso
    if len(destinos_seleccionados) == 0:
      print("\n [ERROR] Ninguno de los IDs de destino ingresados existe.")
      return False

    # Crea un objeto de la clase PaqueteTuristico con los datos ingresados y los destinos seleccionados,
    # y luego llama al metodo crear del repositorio para guardarlo en la base de datos
    paquete = PaqueteTuristico(
        None,
        nombre,
        descripcion,
        fecha_inicio,
        fecha_fin,
        precio,
        True,
        destinos_seleccionados,
    )
    return self.__paquete_repo.crear(paquete)

  def listar_paquetes_disponibles(self):
    # Devuelve solo los paquetes que estan activos o disponibles para reservar
    return self.__paquete_repo.listar_disponibles()

  def cambiar_disponibilidad_paquete(self, paquete_id, disponible):
    # Activa o desactiva un paquete en la base de datos segun su ID
    return self.__paquete_repo.cambiar_disponibilidad(paquete_id, disponible)