from database.conexion import Conexion
from entidades.administrador import Administrador
from entidades.cliente import Cliente
import pymysql


class UsuarioRepository(Conexion):

  def registrar_cliente(self, cliente):
    conexion = self.conectar()
    if conexion is None:
      return False

    try:
      cursor = conexion.cursor()
      sql = """INSERT INTO cliente (rut, primer_nombre, primer_apellido, correo, password_hash)
                     VALUES (%s, %s, %s, %s, %s)"""
      cursor.execute(
          sql,
          (
              cliente.get_rut(),
              cliente.get_primer_nombre(),
              cliente.get_primer_apellido(),
              cliente.get_correo(),
              cliente.get_password_hash(),
          ),
      )
      conexion.commit()
      print("\n [OK] Cliente registrado correctamente.")
      return True
    except pymysql.IntegrityError:
      conexion.rollback()
      print("\n [ERROR] El RUT o correo ya se encuentra registrado.")
      return False
    except pymysql.MySQLError as error:
      conexion.rollback()
      print(f"\n [ERROR SQL] {error}")
      return False
    finally:
      conexion.close()

  def buscar_admin_por_correo(self, correo):
    conexion = self.conectar()
    if conexion is None:
      return None

    try:
      cursor = conexion.cursor()
      sql = """SELECT administrador_id, nombre, correo, password_hash
                     FROM administrador
                     WHERE correo = %s"""
      cursor.execute(sql, (correo,))
      fila = cursor.fetchone()
      if fila:
        return Administrador(
            fila[0], "", "", "", fila[1], fila[2], fila[3], fila[0]
        )
      return None
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return None
    finally:
      conexion.close()

  def buscar_cliente_por_correo(self, correo):
    conexion = self.conectar()
    if conexion is None:
      return None

    try:
      cursor = conexion.cursor()
      sql = """SELECT cliente_id, rut, primer_nombre, primer_apellido, correo, password_hash
                     FROM cliente
                     WHERE correo = %s"""
      cursor.execute(sql, (correo,))
      fila = cursor.fetchone()
      if fila:
        nombre_completo = f"{fila[2]} {fila[3]}"
        return Cliente(
            fila[0],
            fila[1],
            fila[2],
            fila[3],
            nombre_completo,
            fila[4],
            fila[5],
            fila[0],
        )
      return None
    except pymysql.MySQLError as error:
      print(f"\n [ERROR SQL] {error}")
      return None
    finally:
      conexion.close()