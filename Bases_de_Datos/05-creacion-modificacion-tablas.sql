USE sakila; 

CREATE TABLE inventario(
    id_item INT AUTO_INCREMENT PRIMARY KEY,
    nombre_item VARCHAR(120) NOT NULL,
    cantidad int DEFAULT 1
    );



ALTER TABLE inventario
ADD COLUMN precio DECIMAL(6, 2);


SHOW TABLES;
DESC inventario;
SELECT * FROM inventario;
SHOW CREATE TABLE inventario;


CREATE TABLE resenas_peliculas(
    id_resena INT AUTO_INCREMENT PRIMARY KEY,
    titulo_pelicula VARCHAR(100) NOT NULL,
    calificacion INT);

SHOW TABLES;
DESC resenas_peliculas;
SELECT * FROM resenas_peliculas;
SHOW CREATE TABLE resenas_peliculas;

INSERT INTO inventario (nombre_item, cantidad, precio)
VALUES ('Cable HDMI', 5, 5.99), ('USB', 3, 99.8);

DELETE FROM inventario
WHERE nombre_item = 'Cable HDMI'
;
SELECT * FROM inventario;







