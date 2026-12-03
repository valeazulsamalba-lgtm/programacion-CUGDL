CREATE DATABASE db2;
USE db2;
USE sakila;
DROP DATABASE db2;

#Creacion de tablas
CREATE DATABASE IF NOT EXISTS dbpruebas;
USE dbpruebas;
CREATE TABLE ejemplo (
    id INT,
    datos VARCHAR(100)
);

INSERT INTO ejemplo(id, datos) VALUES
(1, "Hola 1");

SELECT * FROM ejemplo;

INSERT INTO ejemplo(id, datos) VALUES
(2, "Hola 2"),
(3, "Hola 3");

SELECT * FROM ejemplo;

UPDATE ejemplo SET id = 7, datos = "Hola 7" WHERE id = 2;

SELECT * FROM ejemplo;

DELETE FROM ejemplo WHERE id = 7;

SELECT * FROM ejemplo;

DROP TABLE ejemplo;

CREATE TABLE ejemplo2(
    id INT,
    fecha DATE
);

SELECT * FROM ejemplo2;

INSERT INTO ejemplo2(id, fecha)
VALUES
(1, '2026-05-23'),
(2, '2026-09-05'),
(3, '2023-11-20'),
(4, NOW());


SELECT * FROM ejemplo2;
SELECT NOW(), CURDATE();

DELETE FROM ejemplo2 WHERE id = 4;

#Crear tabla con incremental
CREATE TABLE tbincremental(
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    datos VARCHAR(100)
);

INSERT INTO tbincremental(datos)
VALUES
    ("HOLA 1"),
    ("HOLA 2"),
    ("HOLA 3");


SELECT * FROM tbincremental;

DELETE FROM tbincremental;

INSERT INTO tbincremental(datos)
VALUES
    ("HOLA 1"),
    ("HOLA 2"),
    ("HOLA 3"),
    ("HOLA 4"),
    ("HOLA 5");

CREATE TABLE tbincremental2(
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    datos VARCHAR(100),
    fecha_hora TIMESTAMP
);

SELECT * FROM tbincremental2;

DELETE FROM tbincremental2;
INSERT INTO tbincremental2(datos, fecha_hora)
VALUES
    ("HOLA 1", CURRENT_TIMESTAMP()),
    ("HOLA 2", CURRENT_TIMESTAMP()),
    ("HOLA 3", CURRENT_TIMESTAMP()),
    ("HOLA 4", CURRENT_TIMESTAMP()),
    ("HOLA 5", CURRENT_TIMESTAMP());

-- Modifica la tabla tbincremental y pone que en el campo de fecha_hora ahora por default el tiempo exacto en el que se creo el registro
ALTER TABLE tbincremental2 MODIFY fecha_hora TIMESTAMP DEFAULT NOW();

-- Inserta datos en la tabla tbincremental2
INSERT INTO tbincremental2(datos)
VALUES
    ("HOLA 6"),
    ("HOLA 7"),
    ("HOLA 8"),
    ("HOLA 9"),
    ("HOLA 10");

SELECT * FROM tbincremental2;

-- Documenta la estructura de la tabla 
DESC tbincremental2;
-- Documenta la instruccion para hacer la tabla
SHOW CREATE TABLE tbincremental2;


-- Reglas de como trabajar una bd
# Las instrucciones CREATE, ALTER, DROP aplican para tablas, bd, indices y vistas (estructuras de datos)
# Jamas hacer cambios en productivo de las 4 estructuras de arriba
# Los cambios se ejecutan con un script y primero se hacen en un entorno de pruebas y luego en productivo
# Siempre que vaya a usar un ALTER, DROP O CREATE siempre se saca un respaldo por si algo sale mal
# Los indices nunca llevan valores nulos
# Las vistas se crean para escenarios especiales (ejemplo: consultas que consuman muchos recursos y que se usen de forma reiterada)

-- Agregar indice
ALTER TABLE tbincremental2 ADD INDEX (datos);

DESC tbincremental2;

-- Vistas
-- Hacer un INNER JOIN entre film_actor, film_category
SELECT f.*, fa.*, fc.* FROM film f
INNER JOIN film_actor fa ON fa.film_id = f.film_id
INNER JOIN actor a ON a.actor_id = fa.actor_id
INNER JOIN film_category fc ON fc.film_id = f.film_id
INNER JOIN 


