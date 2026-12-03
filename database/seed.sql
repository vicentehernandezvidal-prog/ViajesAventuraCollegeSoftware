-- VIAJES AVENTURA: DATOS DE PRUEBA CON HASHES BCRYPT
-- Ejecutar despues de crear las tablas del esquema corregido.
-- ADVERTENCIA: elimina los datos actuales de estas tablas. Solo usar en pruebas.
--
-- CREDENCIALES:
-- Clientes: valentina.rojas@email.cl / Viaje2027!
--           matias.perez@email.cl / Viaje2027!
--           fernanda.diaz@email.cl / Viaje2027!
-- Administradores: camila.admin@viajesaventura.cl / Admin2027!
--                  diego.admin@viajesaventura.cl / Admin2027!
-- Hashes bcrypt con coste 12. Verificar en Python con bcrypt.checkpw().

SET NAMES utf8mb4;
START TRANSACTION;

DELETE FROM registro_auditoria;
DELETE FROM reserva_destino;
DELETE FROM reserva_paquete;
DELETE FROM paquete_destino;
DELETE FROM reserva;
DELETE FROM paquete_turistico;
DELETE FROM destino;
DELETE FROM cliente;
DELETE FROM administrador;

ALTER TABLE registro_auditoria AUTO_INCREMENT = 1;
ALTER TABLE reserva_destino AUTO_INCREMENT = 1;
ALTER TABLE reserva_paquete AUTO_INCREMENT = 1;
ALTER TABLE paquete_destino AUTO_INCREMENT = 1;
ALTER TABLE reserva AUTO_INCREMENT = 1;
ALTER TABLE paquete_turistico AUTO_INCREMENT = 1;
ALTER TABLE destino AUTO_INCREMENT = 1;
ALTER TABLE cliente AUTO_INCREMENT = 1;
ALTER TABLE administrador AUTO_INCREMENT = 1;

INSERT INTO administrador (administrador_id, nombre, correo, password_hash) VALUES
(1, 'Camila Soto', 'camila.admin@viajesaventura.cl', '$2b$12$awzklBFFeHRk5kbiOTa6uOryEybMySAgM27xZFMbVv77VKIhIiHKG'),
(2, 'Diego Morales', 'diego.admin@viajesaventura.cl', '$2b$12$3TRY1CdQgo2zYws78JjxPOAInoegAjP4brBEORN4tYzL4YU7s6rpu');

INSERT INTO cliente (cliente_id, rut, primer_nombre, primer_apellido, correo, password_hash) VALUES
(1, '18.234.567-8', 'Valentina', 'Rojas', 'valentina.rojas@email.cl', '$2b$12$hR0fXarpLZMpzsVN52DhFe3E7aWu0nmlZFnM.UPqlB456xWIP/r4u'),
(2, '16.987.654-3', 'Matias', 'Perez', 'matias.perez@email.cl', '$2b$12$LEW0rIeA1ujjV1NrN9neR.ttyeZpJ2TafAT6rV.ORLXovRqxQoye.'),
(3, '20.123.456-7', 'Fernanda', 'Diaz', 'fernanda.diaz@email.cl', '$2b$12$r8wY8XtsBhdefsZ1xRNMreYi4o3vZBtoFpXlyFzfrMovI8xlh7mdq');

INSERT INTO destino (destino_id, nombre, descripcion, costo_base) VALUES
(1, 'San Pedro de Atacama', 'Desierto, Valle de la Luna y paisajes altiplanicos.', 85000),
(2, 'Torres del Paine', 'Parque nacional, senderos y montanas de la Patagonia.', 120000),
(3, 'Valparaiso', 'Recorrido por cerros, miradores y patrimonio cultural.', 35000),
(4, 'Isla de Pascua', 'Sitios arqueologicos y paisajes costeros.', 250000),
(5, 'Pucon', 'Lagos, volcanes y actividades al aire libre.', 70000);

INSERT INTO paquete_turistico (paquete_id, nombre, descripcion, fecha_inicio, fecha_fin, precio, disponible) VALUES
(1, 'Aventura en el Desierto', 'Experiencia de tres dias en San Pedro de Atacama.', '2027-01-15', '2027-01-17', 220000, TRUE),
(2, 'Patagonia Esencial', 'Experiencia de cuatro dias en Torres del Paine.', '2027-02-10', '2027-02-13', 390000, TRUE),
(3, 'Escapada a la Costa', 'Recorrido de fin de semana por Valparaiso.', '2027-03-06', '2027-03-07', 95000, FALSE);

INSERT INTO paquete_destino (paquete_id, destino_id) VALUES (1,1), (2,2), (3,3);

INSERT INTO reserva (reserva_id, cliente_id, fecha_reserva, estado, total) VALUES
(1, 1, '2026-12-01 10:30:00', 'confirmada', 220000),
(2, 2, '2026-12-02 12:15:00', 'pendiente', 105000),
(3, 3, '2026-12-02 16:45:00', 'confirmada', 390000);

INSERT INTO reserva_paquete (reserva_id, paquete_id) VALUES (1,1), (3,2);
INSERT INTO reserva_destino (reserva_id, destino_id, precio_destino) VALUES (2,3,35000), (2,5,70000);

INSERT INTO registro_auditoria (auditoria_id, administrador_id, fecha_hora, accion, detalle, resultado) VALUES
(1, 1, '2026-12-01 09:00:00', 'CREAR_DESTINO', 'Se registro San Pedro de Atacama.', 'exitoso'),
(2, 1, '2026-12-01 09:15:00', 'CREAR_PAQUETE', 'Se creo Aventura en el Desierto.', 'exitoso'),
(3, 2, '2026-12-02 11:00:00', 'ACTUALIZAR_RESERVA', 'Se reviso la reserva numero 2.', 'exitoso');

COMMIT;

-- CONSULTAS DE COMPROBACION
SELECT cliente_id, rut, primer_nombre, primer_apellido, correo FROM cliente;
SELECT p.nombre AS paquete, d.nombre AS destino, p.fecha_inicio, p.fecha_fin, p.precio, p.disponible
FROM paquete_turistico p LEFT JOIN paquete_destino pd ON pd.paquete_id=p.paquete_id
LEFT JOIN destino d ON d.destino_id=pd.destino_id ORDER BY p.paquete_id;
SELECT r.reserva_id, CONCAT(c.primer_nombre, ' ', c.primer_apellido) AS cliente, r.fecha_reserva, r.estado, r.total
FROM reserva r JOIN cliente c ON c.cliente_id=r.cliente_id ORDER BY r.reserva_id;