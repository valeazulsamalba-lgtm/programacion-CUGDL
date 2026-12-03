USE sakila;

SELECT f.title, a.first_name, a.last_name
FROM film f 
INNER join film_actor fa
    ON f.film_id = fa.film_id
INNER JOIN actor a 
    ON a.actor_id = fa.actor_id;
   

SELECT f.title, l.name
FROM film f 
INNER JOIN language l 
    ON f.language_id = l.language_id;


UPDATE film 
SET rental_rate = 5.99
WHERE film_id = 5;

SELECT * FROM film;

UPDATE actor
SET first_name = 'Sofia',
    last_name = 'Castro'
WHERE actor_id = 12;

SELECT * FROM actor;


INSERT INTO actor (first_name, last_name)
VALUES ('Mateo', 'Ruiz'),
       ('Lucy', 'Sanchez');

DELETE FROM actor
WHERE actor_id = 202; 
               
SELECT rating, COUNT(*) AS total_peliculas
FROM film
GROUP BY rating
ORDER BY total_peliculas DESC;

SELECT film_id, title, rental_rate
FROM film
WHERE rental_rate > 4.00
ORDER BY title ASC;

SELECT c.name, COUNT(*) AS cantidad_peliculas
FROM category c
INNER JOIN film_category fc
    ON c.category_id = fc.category_id
GROUP BY c.category_id, c.name
ORDER BY cantidad_peliculas DESC;


SELECT rating, COUNT(*) AS total_peliculas
FROM film
WHERE rental_duration = 5
GROUP BY rating
ORDER BY total_peliculas DESC;

-- practica

SELECT f.title, c.name
FROM film f 
INNER JOIN film_category fc 
    ON f.film_id = fc.film_id
INNER JOIN category c 
    ON c.category_id = fc.category_id;

SELECT f.title, l.name, f.release_year
FROM film f 
INNER JOIN language l 
    ON f.language_id = l.language_id;

UPDATE film
SET replacement_cost = 19.99
WHERE film_id = 15;

SELECT * FROM film;

UPDATE actor
SET last_name = 'Garcia'
WHERE actor_id = 8;

SELECT * FROM actor;

INSERT INTO category (name)
VALUE ('Documental');

SELECT * FROM category;

INSERT INTO language (name)
VALUE ('portugues');

SELECT * FROM language;

DELETE FROM actor
WHERE actor_id = 205;

DELETE FROM category
WHERE name = 'documental';

SELECT film_id, title, length 
FROM film
WHERE length > 120 
ORDER BY length DESC;

SELECT film_id, title, rental_rate
FROM film
WHERE rental_rate < 3
ORDER BY title ASC;

SELECT rating, COUNT(*) AS total_peliculas
FROM film
GROUP BY rating
