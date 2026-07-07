-- ============================================
-- INDUSTRIAL SENSOR ETL ANALYTICS
-- ============================================
-- 1. Total number of sensor records
SELECT COUNT(*) AS total_records
FROM sensor_data;
-- 2. Machine type distribution
SELECT
    "Type",
    COUNT(*) AS total_machines
FROM sensor_data
GROUP BY "Type"
ORDER BY total_machines DESC;
-- 3. Failure category distribution
SELECT
    failure_category,
    COUNT(*) AS total_failures
FROM sensor_data
GROUP BY failure_category
ORDER BY total_failures DESC;
-- 4. Average torque and rotational speed by machine type
SELECT
    "Type",
    ROUND(AVG("Torque [Nm]"),2) AS avg_torque,
    ROUND(AVG("Rotational speed [rpm]"),2) AS avg_speed
FROM sensor_data
GROUP BY "Type";
-- 5. Average temperature difference by machine type
SELECT
    "Type",
    ROUND(AVG(temperature_difference),2) AS avg_temperature_difference
FROM sensor_data
GROUP BY "Type";
-- 6. Top 10 machines with highest estimated power
SELECT
    "Product ID",
    power_estimate
FROM sensor_data
ORDER BY power_estimate DESC
LIMIT 10;
-- 7. Machines with High tool wear
SELECT
    "Product ID",
    "Tool wear [min]",
    tool_wear_category
FROM sensor_data
WHERE tool_wear_category = 'High';
-- 8. Machine types having more than 100 failures
SELECT
    "Type",
    COUNT(*) AS failures
FROM sensor_data
WHERE "Machine failure" = 1
GROUP BY "Type"
HAVING COUNT(*) > 100;
-- 9. CTE Example
WITH avg_power AS (
    SELECT AVG(power_estimate) AS average_power
    FROM sensor_data
)
SELECT
    "Product ID",
    power_estimate
FROM sensor_data, avg_power
WHERE power_estimate > average_power
ORDER BY power_estimate DESC;
-- 10. Window Function - Rank machines by power
SELECT
    "Product ID",
    power_estimate,
    RANK() OVER (ORDER BY power_estimate DESC) AS power_rank
FROM sensor_data;
-- 11. Window Function - Row Number by Machine Type
SELECT
    "Product ID",
    "Type",
    power_estimate,
    ROW_NUMBER() OVER (
        PARTITION BY "Type"
        ORDER BY power_estimate DESC
    ) AS machine_rank
FROM sensor_data;
-- 12. CASE Statement - Temperature Status
SELECT
    "Product ID",
    temperature_difference,
    CASE
        WHEN temperature_difference < 10 THEN 'Normal'
        WHEN temperature_difference BETWEEN 10 AND 15 THEN 'Moderate'
        ELSE 'High'
    END AS temperature_status
FROM sensor_data;