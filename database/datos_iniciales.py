from database.conexion import Conexion
from seguridad.password_service import PasswordService


# Esta clase carga datos iniciales automaticamente la primera vez que se abre el sistema
class DatosIniciales(Conexion):

  def cargar(self):
    conexion = self.conectar()
    if conexion is None:
      return

    try:
      cursor = conexion.cursor()

      # 1. Crea un administrador por defecto si la tabla esta vacia
      cursor.execute("SELECT COUNT(*) FROM administrador")
      if cursor.fetchone()[0] == 0:
        hash_admin = PasswordService.generar_hash("admin12345678")
        cursor.execute(
            "INSERT INTO administrador (nombre, correo, password_hash)"
            " VALUES (%s, %s, %s)",
            ("Administrador General", "admin@viajes.cl", hash_admin),
        )

      # 2. Carga los 3 destinos de Chile y 3 de EE.UU. si la tabla esta vacia
      cursor.execute("SELECT COUNT(*) FROM destino")
      if cursor.fetchone()[0] == 0:
        destinos_iniciales = [
            ("Santiago", "Tour cultural y cordillera en Chile", 120000),
            ("Calama", "Expedición a San Pedro de Atacama", 250000),
            ("Punta Arenas", "Aventura en Torres del Paine", 380000),
            ("Miami", "Playas y compras en Estados Unidos", 850000),
            ("Nueva York", "Recorrido urbano por Manhattan", 980000),
            ("Orlando", "Parques temáticos en Florida", 920000),
        ]
        cursor.executemany(
            "INSERT INTO destino (nombre, descripcion, costo_base) VALUES"
            " (%s, %s, %s)",
            destinos_iniciales,
        )

      # 3. Crea 2 paquetes de ejemplo si no hay paquetes registrados
      cursor.execute("SELECT COUNT(*) FROM paquete_turistico")
      if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO paquete_turistico (nombre, descripcion, fecha_inicio,"
            " fecha_fin, precio, disponible) VALUES (%s, %s, %s, %s, %s, %s)",
            (
                "Escapada Santiago",
                "Paquete nacional todo incluido",
                "2026-12-15",
                "2026-12-20",
                120000,
                1,
            ),
        )
        paquete_chile_id = cursor.lastrowid
        cursor.execute(
            "SELECT destino_id FROM destino WHERE nombre = %s LIMIT 1",
            ("Santiago",),
        )
        fila_stgo = cursor.fetchone()
        if fila_stgo:
          cursor.execute(
              "INSERT INTO paquete_destino (paquete_id, destino_id) VALUES"
              " (%s, %s)",
              (paquete_chile_id, fila_stgo[0]),
          )

        cursor.execute(
            "INSERT INTO paquete_turistico (nombre, descripcion, fecha_inicio,"
            " fecha_fin, precio, disponible) VALUES (%s, %s, %s, %s, %s, %s)",
            (
                "Aventura Internacional Miami",
                "Paquete internacional a Estados Unidos",
                "2027-01-10",
                "2027-01-17",
                850000,
                1,
            ),
        )
        paquete_eeuu_id = cursor.lastrowid
        cursor.execute(
            "SELECT destino_id FROM destino WHERE nombre = %s LIMIT 1",
            ("Miami",),
        )
        fila_miami = cursor.fetchone()
        if fila_miami:
          cursor.execute(
              "INSERT INTO paquete_destino (paquete_id, destino_id) VALUES"
              " (%s, %s)",
              (paquete_eeuu_id, fila_miami[0]),
          )

      conexion.commit()
    except Exception:
      conexion.rollback()
    finally:
      conexion.close()