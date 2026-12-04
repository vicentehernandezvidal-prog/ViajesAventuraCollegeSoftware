from database.conexion import Conexion
import pymysql


class PaqueteRepository(Conexion):

  def crear(self, paquete):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = """INSERT INTO paquete_turistico (nombre, descripcion, fecha_inicio, fecha_fin, precio, disponible)
                     VALUES (%s, %s, %s, %s, %s, %s)"""
      cursor.execute(
          sql,
          (
              paquete.get_nombre(),
              paquete.get_descripcion(),
              paquete.get_fecha_inicio(),
              paquete.get_fecha_fin(),
              paquete.get_precio(),
              paquete.get_disponible(),
          ),
      )

      paquete_id = cursor.lastrowid

      sql_detalle = (
          "INSERT INTO paquete_destino (paquete_id, destino_id) VALUES (%s, %s)"
      )
      for destino in paquete.get_destinos():
        cursor.execute(sql_detalle, (paquete_id, destino.get_destino_id()))

      conexion.commit()
      print("\n [OK] Paquete turístico creado correctamente.")
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()

  def listar_disponibles(self):
    conexion = self.conectar()
    if conexion is None:
      return []

    try:
      cursor = conexion.cursor()
      sql = """SELECT p.paquete_id, p.nombre, p.descripcion, p.fecha_inicio, p.fecha_fin, p.precio, p.disponible,
                            GROUP_CONCAT(d.nombre SEPARATOR ', ') AS destinos
                     FROM paquete_turistico p
                     LEFT JOIN paquete_destino pd ON p.paquete_id = pd.paquete_id
                     LEFT JOIN destino d ON pd.destino_id = d.destino_id
                     WHERE p.disponible = TRUE
                     GROUP BY p.paquete_id"""
      cursor.execute(sql)
      return cursor.fetchall()
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return []
    finally:
      conexion.close()

  def cambiar_disponibilidad(self, paquete_id, disponible):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = "UPDATE paquete_turistico SET disponible = %s WHERE paquete_id = %s"
      cursor.execute(sql, (disponible, paquete_id))
      conexion.commit()
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()