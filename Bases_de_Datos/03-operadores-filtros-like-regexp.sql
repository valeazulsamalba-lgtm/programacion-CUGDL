 -- OPERADORES RELACIONALES

USE sakila;
SELECT * FROM film WHERE replacement_cost <10;
SELECT * FROM film WHERE replacement_cost >20;
SELECT * FROM film WHERE replacement_cost <=15;
SELECT * FROM film WHERE replacement_cost >=30;
SELECT * FROM film WHERE rental_duration =3;
SELECT * FROM film WHERE rental_duration !=3;
SELECT * FROM film WHERE rental_duration <>3;

-- Operadores logicos

SELECT * from film WHERE replacement_cost >15 AND rental_duration=5;
SELECT * from film WHERE replacement_cost >15 OR rental_duration=5;
SELECT * from film WHERE replacement_cost >15 XOR rental_duration=5;
SELECT * FROM film WHERE !(rental_duration>3);

-- Operadores logicos, relacionales y agrupacion ()

SELECT * from film WHERE rental_duration >= 4 AND length >=100 OR replacement_cost >30;
SELECT * from film WHERE rental_duration >= 4 AND length >=100;
SELECT * from film WHERE length >=100 OR replacement_cost >30;

SELECT * from film WHERE length<=100 OR ((rental_duration =5 XOR rental_duration =2) AND (replacement_cost >15 or rating ="G"));

-- caracteres comodin % _

SELECT * from film WHERE special_features LIKE '%Deleted Scenes%';
SELECT * from film WHERE special_features LIKE '%Deleted Scenes';
SELECT * from film WHERE special_features LIKE 'Deleted Scenes%';

SELECT * from film WHERE special_features NOT LIKE '%Deleted Scenes%';
SELECT * from film WHERE special_features NOT LIKE '%Deleted Scenes';
SELECT * from film WHERE special_features NOT LIKE 'Deleted Scenes%';

SELECT * from film WHERE !(special_features LIKE !'%Deleted Scenes%');
SELECT * from film WHERE !(special_features LIKE !'%Deleted Scenes');
SELECT * from film WHERE !(special_features LIKE !'Deleted Scenes%');

SELECT * from film WHERE description like 'A_F%';
SELECT * from film WHERE description like 'A_%K';
SELECT * from film WHERE description like '_ T%';

SELECT * from film where description REGEXP 'A [F]*';
SELECT * from film where description REGEXP 'A [TF].*';

SELECT * from film WHERE description REGEXP 'A [TF].*' and rating like '%G%'




