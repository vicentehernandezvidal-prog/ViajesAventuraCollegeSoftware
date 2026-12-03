-- VIAJES AVENTURA
-- Esquema relacional para MySQL 8.0.16 o superior
-- Motor: InnoDB | Codificacion: utf8mb4
--
-- Criterios aplicados:
-- 1. Los identificadores se generan con AUTO_INCREMENT.
-- 2. Las fechas usan DATE o DATETIME, no VARCHAR.
-- 3. Los importes usan DECIMAL para evitar errores de precision de DOUBLE.
--    Se usa DECIMAL(12,0) porque los montos del proyecto se expresan en CLP.
-- 4. reserva_destino tiene clave primaria compuesta para impedir duplicados.
-- 5. Se incorpora registro_auditoria, presente en el modelo ER revisado.
--
-- Ejecuta este script dentro de la base de datos que corresponda.

SET NAMES utf8mb4;

CREATE TABLE administrador (
    administrador_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    nombre VARCHAR(255) NOT NULL,
    correo VARCHAR(254) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    PRIMARY KEY (administrador_id),
    UNIQUE KEY uq_administrador_correo (correo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE cliente (
    cliente_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    rut VARCHAR(12) NOT NULL,
    primer_nombre VARCHAR(100) NOT NULL,
    primer_apellido VARCHAR(100) NOT NULL,
    correo VARCHAR(254) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    PRIMARY KEY (cliente_id),
    UNIQUE KEY uq_cliente_rut (rut),
    UNIQUE KEY uq_cliente_correo (correo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE destino (
    destino_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    costo_base DECIMAL(12,0) NOT NULL,
    PRIMARY KEY (destino_id),
    CONSTRAINT chk_destino_costo_base
        CHECK (costo_base >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE paquete_turistico (
    paquete_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    precio DECIMAL(12,0) NOT NULL,
    disponible BOOLEAN NOT NULL DEFAULT TRUE,
    PRIMARY KEY (paquete_id),
    CONSTRAINT chk_paquete_precio
        CHECK (precio >= 0),
    CONSTRAINT chk_paquete_fechas
        CHECK (fecha_fin >= fecha_inicio)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE reserva (
    reserva_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    cliente_id INT UNSIGNED NOT NULL,
    fecha_reserva DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    estado VARCHAR(30) NOT NULL,
    total DECIMAL(12,0) NOT NULL,
    PRIMARY KEY (reserva_id),
    KEY idx_reserva_cliente (cliente_id),
    CONSTRAINT chk_reserva_total
        CHECK (total >= 0),
    CONSTRAINT fk_reserva_cliente
        FOREIGN KEY (cliente_id)
        REFERENCES cliente (cliente_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE reserva_destino (
    reserva_id INT UNSIGNED NOT NULL,
    destino_id INT UNSIGNED NOT NULL,
    precio_destino DECIMAL(12,0) NOT NULL,
    PRIMARY KEY (reserva_id, destino_id),
    KEY idx_reserva_destino_destino (destino_id),
    CONSTRAINT chk_reserva_destino_precio
        CHECK (precio_destino >= 0),
    CONSTRAINT fk_reserva_destino_reserva
        FOREIGN KEY (reserva_id)
        REFERENCES reserva (reserva_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT fk_reserva_destino_destino
        FOREIGN KEY (destino_id)
        REFERENCES destino (destino_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE reserva_paquete (
    reserva_id INT UNSIGNED NOT NULL,
    paquete_id INT UNSIGNED NOT NULL,
    PRIMARY KEY (reserva_id),
    KEY idx_reserva_paquete_paquete (paquete_id),
    CONSTRAINT fk_reserva_paquete_reserva
        FOREIGN KEY (reserva_id)
        REFERENCES reserva (reserva_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT fk_reserva_paquete_paquete
        FOREIGN KEY (paquete_id)
        REFERENCES paquete_turistico (paquete_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE paquete_destino (
    paquete_id INT UNSIGNED NOT NULL,
    destino_id INT UNSIGNED NOT NULL,
    PRIMARY KEY (paquete_id, destino_id),
    KEY idx_paquete_destino_destino (destino_id),
    CONSTRAINT fk_paquete_destino_paquete
        FOREIGN KEY (paquete_id)
        REFERENCES paquete_turistico (paquete_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT fk_paquete_destino_destino
        FOREIGN KEY (destino_id)
        REFERENCES destino (destino_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE registro_auditoria (
    auditoria_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    administrador_id INT UNSIGNED NOT NULL,
    fecha_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    accion VARCHAR(100) NOT NULL,
    detalle TEXT,
    resultado VARCHAR(30) NOT NULL,
    PRIMARY KEY (auditoria_id),
    KEY idx_auditoria_administrador (administrador_id),
    KEY idx_auditoria_fecha (fecha_hora),
    CONSTRAINT fk_auditoria_administrador
        FOREIGN KEY (administrador_id)
        REFERENCES administrador (administrador_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- IMPORTANTE PARA LA LOGICA DE LA APLICACION:
-- Una reserva debe corresponder a un paquete O a uno o mas destinos.
-- MySQL no garantiza esa exclusividad entre estas dos tablas mediante
-- estas claves foraneas. Validarlo en la aplicacion, idealmente dentro
-- de una transaccion, antes de guardar la reserva.
--
-- SEGURIDAD:
-- password_hash debe almacenar hashes seguros (por ejemplo Argon2id o
-- bcrypt), nunca contrasenas en texto plano.
-- No permitir que el administrador ejecute SQL arbitrario desde la interfaz.
-- Usar consultas preparadas/parametrizadas en la aplicacion.