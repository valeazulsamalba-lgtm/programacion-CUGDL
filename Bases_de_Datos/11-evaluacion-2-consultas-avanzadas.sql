

USE sakila;

-- 1 Obtener la informacion del staff ordenados de manera descendente por nombre y aquellos cuyo apellido inice con A F M Z
SELECT * 
FROM staff
WHERE last_name REGEXP '^[AFMZ]'
ORDER BY first_name DESC;

-- 2 Obtener de staff lo que se le vende a cada uno de ellos mostrando de menor a mayor
SELECT 
    s.staff_id,
    s.first_name,
    s.last_name,
    COUNT(p.payment_id) AS total_productos_vendidos,
    SUM(p.amount) AS dinero_total
FROM staff s
JOIN payment p ON s.staff_id = p.staff_id
GROUP BY s.staff_id, s.first_name, s.last_name
ORDER BY dinero_total ASC;

-- 3 Muestra los elementos customer que no esten activos y cuyos apellidos se encuentren enntre M y Z ordenados de manera ascendente
SELECT *
FROM customer
WHERE active = 0
    AND LEFT(last_name, 1) BETWEEN 'M' AND 'Z'
ORDER BY last_name ASC;

-- 4 Muestra todos los films con su respectiva categoria
SELECT 
    f.film_id,
    f.title AS pelicula,
    c.name AS categoria
FROM film f
JOIN film_category fc ON f.film_id = fc.film_id
JOIN category c ON fc.category_id = c.category_id;

-- 5 Muestra que actores han participado en que films
SELECT 
    a.actor_id, 
    a.first_name, 
    a.last_name, 
    f.title AS pelicula
FROM actor a
JOIN film_actor fa ON a.actor_id = fa.actor_id
JOIN film f ON fa.film_id = f.film_id;

-- 6 Muestra el staff de donde son, de que pais y ciudad
SELECT 
    s.staff_id, 
    s.first_name, 
    s.last_name, 
    ci.city AS ciudad, 
    co.country AS pais
FROM staff s
JOIN address a ON s.address_id = a.address_id
JOIN city ci ON a.city_id = ci.city_id
JOIN country co ON ci.country_id = co.country_id;

-- 7 Obtener el staff que vende mas de 100
SELECT 
    s.staff_id,
    s.first_name,
    s.last_name,
    COUNT(p.payment_id) AS total_productos_vendidos,
    SUM(p.amount) AS dinero_total
FROM staff s
JOIN payment p ON s.staff_id = p.staff_id
GROUP BY s.staff_id, s.first_name, s.last_name
HAVING dinero_total > 100
ORDER BY dinero_total ASC;

-- 8 Agrupa los films por rating y sobre el resultado aplica 3 funciones de agrupacion matematica
SELECT 
    rating, 
    COUNT(*) AS total_peliculas,
    AVG(length) AS duracion_promedio,
    MAX(replacement_cost) AS costo_reemplazo_max
FROM film
GROUP BY rating;

-- 9 Aplica producto cartesiano address y store
SELECT * 
FROM address 
CROSS JOIN store;

-- 10 En staff aplica un filtro que contenga funciones de cadena(2) y fecha(2)
SELECT * 
FROM staff
WHERE LENGTH(first_name) > 3        -- Longitud del nombre mayor a 3
  AND UPPER(last_name) LIKE 'H%'    -- Apellido en mayúsculas inicia con 'H'
  AND YEAR(last_update) = 2006      -- Año de última actualización igual a 2006
  AND MONTH(last_update) = 2;       -- Mes de última actualización igual a febrero (2)
