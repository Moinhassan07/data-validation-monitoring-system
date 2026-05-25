-- 1. Check duplicate trip records
SELECT bike_id, trip_date, start_time, end_time, COUNT(*) AS duplicate_count
FROM bike_operations
GROUP BY bike_id, trip_date, start_time, end_time
HAVING COUNT(*) > 1;

-- 2. Check missing critical values
SELECT *
FROM bike_operations
WHERE bike_id IS NULL
   OR trip_date IS NULL
   OR start_time IS NULL
   OR end_time IS NULL
   OR operator_name IS NULL;

-- 3. Check invalid battery range
SELECT *
FROM bike_operations
WHERE battery_used_percent < 0
   OR battery_used_percent > 100;

-- 4. Check suspicious distance values
SELECT *
FROM bike_operations
WHERE distance_km < 0
   OR distance_km > 100;

-- 5. Check invalid bike ID format
SELECT *
FROM bike_operations
WHERE bike_id NOT LIKE 'EVB%';

-- 6. Check invalid trip date format
SELECT *
FROM bike_operations
WHERE trip_date NOT LIKE '____-__-__';

-- 7. Check incorrect time sequence
SELECT *
FROM bike_operations
WHERE end_time <= start_time;

