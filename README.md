# docker_sql_and_terraform
Practice for Data Engineering Zoomcamp 2026

## SQL solution


#### question 3
SELECT COUNT(*)
FROM public.green_taxi_trips_2025_11 t
WHERE lpep_pickup_datetime between '2025-11-01' and '2025-12-01'
AND trip_distance <= 1;

#### question 4
SELECT DATE(lpep_pickup_datetime) AS pickup_date,
       MAX(trip_distance) AS max_distance
FROM public.green_taxi_trips_2025_11
WHERE trip_distance < 100
GROUP BY DATE(lpep_pickup_datetime)
ORDER BY max_distance DESC
LIMIT 1;


#### question 5
SELECT zpu."Zone" AS pickup_zone,
       SUM(t.total_amount) AS total_amount_sum
FROM public.green_taxi_trips_2025_11 t
JOIN zones zpu ON t."PULocationID" = zpu."LocationID"
WHERE DATE(t.lpep_pickup_datetime) = '2025-11-18'
GROUP BY zpu."Zone"
ORDER BY total_amount_sum DESC
LIMIT 1;

#### question 6
SELECT 
       MAX(t.tip_amount) AS max_tip,
	   zdo."Zone" AS drop_off_zone
FROM public.green_taxi_trips_2025_11 t
JOIN zones zpu ON t."PULocationID" = zpu."LocationID"
JOIN zones zdo ON t."DOLocationID" = zdo."LocationID"
WHERE zpu."Zone" = 'East Harlem North'
and  lpep_pickup_datetime between '2025-11-01' and '2025-12-01'
GROUP BY zdo."Zone"
ORDER BY max_tip DESC
LIMIT 1;



