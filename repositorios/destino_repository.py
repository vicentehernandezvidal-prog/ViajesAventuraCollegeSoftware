from database.conexion import Conexion
import pymysql


class DestinoRepository(Conexion):

  def crear(self, destino):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = (
          "INSERT INTO destino (nombre, descripcion, costo_base) VALUES (%s,"
          " %s, %s)"
      )
      cursor.execute(
          sql,
          (
              destino.get_nombre(),
              destino.get_descripcion(),
              destino.get_costo_base(),
          ),
      )
      conexion.commit()
      print("\n [OK] Destino creado correctamente.")
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()

  def listar(self):
    conexion = self.conectar()
    if conexion is None:
      return []

    try:
      cursor = conexion.cursor()
      sql = "SELECT destino_id, nombre, descripcion, costo_base FROM destino"
      cursor.execute(sql)
      return cursor.fetchall()
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return []
    finally:
      conexion.close()

  def actualizar(self, destino):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = """UPDATE destino
                     SET nombre = %s, descripcion = %s, costo_base = %s
                     WHERE destino_id = %s"""
      cursor.execute(
          sql,
          (
              destino.get_nombre(),
              destino.get_descripcion(),
              destino.get_costo_base(),
              destino.get_destino_id(),
          ),
      )
      conexion.commit()
      print("\n [OK] Destino actualizado correctamente.")
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()

  def eliminar(self, destino_id):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = "DELETE FROM destino WHERE destino_id = %s"
      cursor.execute(sql, (destino_id,))
      conexion.commit()
      print("\n [OK] Destino eliminado correctamente.")
      return True
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()