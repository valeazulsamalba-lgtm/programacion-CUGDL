use sakila;

SELECT * FROM film;
SELECT * FROM film GROUP BY rental_duration;
SELECT rental_duration, COUNT(*), SUM(replacement_cost) FROM film GROUP BY rental_duration;
SELECT rental_duration, COUNT(*), SUM(replacement_cost) FROM film WHERE replacement_cost > 20 GROUP BY rental_duration;

-- Agrupamiento y ordenamiento

SELECT * FROM film;
SELECT rental_duration, COUNT(*) AS cuenta, SUM(replacement_cost) AS suma FROM film GROUP BY rental_duration ORDER BY suma;

SELECT rental_duration, COUNT(*) AS cuenta, SUM(replacement_cost) AS suma FROM film GROUP BY rental_duration ORDER BY suma ASC; -- ACS Acender
SELECT rental_duration, COUNT(*) AS cuenta, SUM(replacement_cost) AS suma FROM film GROUP BY rental_duration ORDER BY suma DESC;  -- desc decender

SELECT rental_duration, COUNT(*) AS cuenta, SUM(replacement_cost) AS suma FROM film GROUP BY rental_duration ORDER BY suma, cuenta ASC; 
SELECT rental_duration, COUNT(*) AS cuenta, SUM(replacement_cost) AS suma FROM film GROUP BY rental_duration ORDER BY suma, cuenta DESC;

-- uso de order by

SELECT * FROM film;
SELECT * FROM film ORDER BY title ASC;
SELECT * FROM film ORDER BY title DESC;

SELECT * FROM film ORDER BY title asc, special_features ASC;
SELECT * FROM film ORDER BY special_features ASC, title ASC;

SELECT * FROM film ORDER BY title DESC, special_features DESC;
SELECT * FROM film ORDER BY special_features DESC, title DESC;

SELECT * FROM film ORDER BY title ASC;
SELECT * FROM film ORDER BY title DESC;

-- having where

SELECT COUNT(*) as cuenta, sum(replacement_cost) FROM film GROUP BY rental_duration;
SELECT COUNT(*) AS cuenta, SUM(replacement_cost) FROM film GROUP BY rental_duration HAVING SUM(rental_duration) >= 4000;





