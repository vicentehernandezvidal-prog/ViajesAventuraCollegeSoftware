from database.conexion import Conexion
import pymysql


class SolicitudViajeRepository(Conexion):

  def crear(self, solicitud):
    tiene_paquetes = len(solicitud.get_paquetes()) > 0
    tiene_destinos = len(solicitud.get_destinos()) > 0

    if tiene_paquetes == tiene_destinos:
      print(
          "\n [ERROR] La solicitud debe contener un paquete O uno o más"
          " destinos."
      )
      return False

    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = """INSERT INTO solicitud_viaje (cliente_id, estado, total)
                     VALUES (%s, %s, %s)"""
      cursor.execute(
          sql,
          (
              solicitud.get_cliente_id(),
              solicitud.get_estado().lower(),
              solicitud.get_total(),
          ),
      )

      solicitud_id = cursor.lastrowid

      if tiene_paquetes:
        paquete = solicitud.get_paquetes()[0]
        cursor.execute(
            "INSERT INTO solicitud_paquete (solicitud_id, paquete_id) VALUES"
            " (%s, %s)",
            (solicitud_id, paquete.get_paquete_id()),
        )
      else:
        for destino in solicitud.get_destinos():
          cursor.execute(
              "INSERT INTO solicitud_destino (solicitud_id, destino_id,"
              " precio_destino) VALUES (%s, %s, %s)",
              (
                  solicitud_id,
                  destino.get_destino_id(),
                  destino.get_costo_base(),
              ),
          )

      conexion.commit()
      print("\n [OK] Solicitud de viaje registrada correctamente.")
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()

  def listar_por_cliente(self, cliente_id):
    conexion = self.conectar()
    if conexion is None:
      return []

    try:
      cursor = conexion.cursor()
      sql = """SELECT solicitud_id, fecha_solicitud, estado, total
                     FROM solicitud_viaje
                     WHERE cliente_id = %s"""
      cursor.execute(sql, (cliente_id,))
      return cursor.fetchall()
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return []
    finally:
      conexion.close()

  def listar_todas(self):
    conexion = self.conectar()
    if conexion is None:
      return []

    try:
      cursor = conexion.cursor()
      sql = """SELECT s.solicitud_id, CONCAT(c.primer_nombre, ' ', c.primer_apellido), c.rut, s.fecha_solicitud, s.estado, s.total
                     FROM solicitud_viaje s
                     INNER JOIN cliente c ON s.cliente_id = c.cliente_id"""
      cursor.execute(sql)
      return cursor.fetchall()
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return []
    finally:
      conexion.close()