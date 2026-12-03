USE sakila;

SELECT f.title, a.first_name, a.last_name
FROM film f
INNER JOIN film_actor fa
    ON f.film_id = fa.film_id
INNER JOIN actor a
    ON fa.actor_id = a.actor_id;

SELECT f.title, c.name
FROM film f
INNER JOIN film_category fc 
    ON f.film_id = fc.film_id
INNER JOIN category c
    ON fc.category_id = c.category_id;

SELECT f.title, l.name
FROM film f
INNER JOIN language l
    ON f.language_id = l.language_id;


SELECT f.title, a.first_name, a.last_name
FROM film f 
INNER JOIN  film_actor fa 
    ON f.film_id = fa.film_id
INNER JOIN actor a
    ON fa.actor_id = a.actor_id;

SELECT f.title, c.name
FROM film f
INNER JOIN film_category fc 
    ON f.film_id = fc.film_id
INNER JOIN category c 
    ON fc.category_id = c.category_id;

SELECT f.title, l.name
FROM film f 
INNER JOIN language l 
    ON f.language_id = l.language_id;
