
-- Most common diseases
SELECT Disease, COUNT(*) AS total_cases
FROM healthcare
GROUP BY Disease
ORDER BY total_cases DESC;

-- Treatment success rate
SELECT Treatment,
COUNT(*) AS total_patients,
SUM(CASE WHEN Outcome='Recovered' THEN 1 ELSE 0 END) AS recovered
FROM healthcare
GROUP BY Treatment;

-- Average hospital stay
SELECT Disease,
AVG(Length_of_Stay) AS avg_stay
FROM healthcare
GROUP BY Disease;

-- Treatment cost analysis
SELECT Disease,
AVG(Cost) AS avg_cost
FROM healthcare
GROUP BY Disease;
