USE sakila;

CREATE VIEW FilmCategoryActor AS 
SELECT f.*, fa.actor_id, fc.category_id, c.name, a.first_name, a.last_name FROM film f
INNER JOIN film_actor fa ON fa.film_id = f.film_id
INNER JOIN actor a ON a.actor_id = fa.actor_id
INNER JOIN film_category fc ON fc.film_id = f.film_id
INNER JOIN category c ON c.category_id = fc.category_id;

SELECT * FROM FilmCategoryActor;

EXPLAIN ANALYZE SELECT * FROM FilmCategoryActor;

EXPLAIN ANALYZE SELECT f.*, fa.*, fc.*, c.name, a.first_name, a.last_name FROM film f
INNER JOIN film_actor fa ON fa.film_id = f.film_id
INNER JOIN actor a ON a.actor_id = fa.actor_id
INNER JOIN film_category fc ON fc.film_id = f.film_id
INNER JOIN category c ON c.category_id = fc.category_id;

DROP VIEW filmcategoryactor;

ALTER VIEW filmcategoryactor AS SELECT f.*, fa.actor_id FROM film f
INNER JOIN film_actor fa ON fa.film_id = f.film_id;

SELECT * FROM filmcategoryactor;

SELECT f.*, fa.actor_id, fc.category_id, c.name, a.first_name, a.last_name FROM film f
INNER JOIN film_actor fa ON fa.film_id = f.film_id
INNER JOIN actor a ON a.actor_id = fa.actor_id
INNER JOIN film_category fc ON fc.film_id = f.film_id
INNER JOIN category c ON c.category_id = fc.category_id;

