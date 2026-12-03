-- crear base de datos, hacer tabla con datos numerico, caracteres y fecha, autoincrementarr(numerico), campo de texto indice, se insertan 3 registros y modificar uno, vista

-- base de datos
CREATE DATABASE examen;
USE examen;
 SELECT * FROM examen;
 
-- crear tabla
CREATE TABLE tabla1(
    id_examen INT AUTO_INCREMENT PRIMARY KEY,
    nombre_alumno VARCHAR(100), 
    fecha_aplicacion DATE
);

--  insertar valores
INSERT INTO tabla1(nombre_alumno, fecha_aplicacion)
VALUES ('Azul', NOW()),
       ('Dafne', NOW()),
       ('Samantha', NOW() );

-- agregar index a texto
ALTER TABLE tabla1 ADD INDEX (nombre_alumno);

-- modificar
ALTER TABLE tabla1 MODIFY fecha_aplicacion TIMESTAMP;
UPDATE tabla1 SET nombre_alumno = 'Sammy' WHERE nombre_alumno = 'Samantha' ;

-- View
CREATE VIEW vista_examen AS
SELECT id_examen, nombre_alumno, fecha_aplicacion
FROM tabla1;

SELECT * FROM vista_examen;

SELECT * FROM tabla1;
DESC tabla1