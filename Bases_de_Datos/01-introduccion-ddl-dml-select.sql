/*
Clase del 07/10/2026
SQL Comandos
DDL - DATA DEFINITION LANGUAGE
    CREATE
    DROP
MDL - DATA MANIPULATION LANGUAGE 
    SELECT
    CREATE VIEW
UDL - 
    INSERT
    DELETE
    UPDATE
*/

-- CREATE DATABASE prueba1;
-- DROP DATABASE prueba1;

#Crear bases de datos (prueba1, prueba2, prueba3)
-- CREATE DATABASE prueba2;
-- CREATE DATABASE prueba3;
-- CREATE DATABASE prueba4;

#Borrar bases de datos (prueba1, prueba2, prueba3)
-- DROP DATABASE prueba2;
-- DROP DATABASE prueba3;
-- DROP DATABASE prueba4;

USE sakila;
#USE sys;

-- SELECT [DATOS QUE QUEREMOS] FROM [TABLA]
-- Query Actor
/*SELECT * FROM actor;
SELECT * FROM address;
SELECT * FROM category;
SELECT * FROM city;
SELECT * FROM country;
SELECT * FROM customer;
SELECT * FROM film;
SELECT * FROM film_actor;
SELECT * FROM film_category;
SELECT * FROM film_text;
SELECT * FROM inventory;
SELECT * FROM language;
SELECT * FROM payment;
SELECT * FROM rental;
SELECT * FROM staff; 
SELECT * FROM store;*/

/*#Aqui nos traemos el campo de first_name de la tabla actor
SELECT actor.first_name FROM actor;
#Con esto traemos los campos de actor
SELECT actor.first_name, actor.actor_id, actor.last_name, actor.last_update FROM actor;
SELECT actor.* FROM actor;*/

#Si le pones un espacio despues d ela tabla y escribes algo ese sera otra forma de llamar esa tabla
SELECT a.first_name, a.actor_id, a.last_name, a.last_update FROM actor a;




