SELECT AVG(rating) AS AVERAGE_RATING
FROM movies, ratings
WHERE id = movie_id
AND year = 2012;
