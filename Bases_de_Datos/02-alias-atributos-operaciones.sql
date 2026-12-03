use sakila;

/*SELECT a.* FROM actor a;
SELECT ad.* FROM address ad;
SELECT ca.* FROM category ca;
SELECT c.* FROM city c;
SELECT co.* FROM country co;
SELECT cu.* FROM customer cu;
SELECT f.* FROM film f;
SELECT fa.* FROM film_actor fa;
SELECT fc.* FROM film_category fc;
SELECT ft.* FROM film_text ft;
SELECT i.* FROM inventory i;
SELECT l.* FROM language l;
SELECT p.* FROM payment p;
SELECT r.* FROM rental r;
SELECT sta.* FROM staff sta; 
SELECT sto.* FROM store sto;
*/

-- Manejo de atributos
/*SELECT actor_id, first_name, last_name, last_update FROM actor;
SELECT a.actor_id, a.first_name, a.last_name, a.last_update FROM actor a;
SELECT a.* FROM actor a;

SELECT c.category_id, c.name, c.last_update FROM category c;
SELECT c.* FROM category c;

-- Alias atributos
SELECT a.actor_id AS id, a.first_name AS nombres, a.last_name AS apellidos, a.last_update AS ultima_modificacion  FROM actor a;
SELECT c.category_id AS id, c.name AS categoria, c.last_update AS ultima_modificacion FROM category c;*/

-- unciones agregadas
SELECT * FROM payment;
SELECT amount*800 AS utilidad FROM payment;

