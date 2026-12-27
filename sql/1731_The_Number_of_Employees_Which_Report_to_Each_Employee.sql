# Write your MySQL query statement below
SELECT reports_to AS employee_id,
    (SELECT name FROM Employees WHERE employee_id = e.reports_to) AS name,
    COUNT(DISTINCT employee_id) AS reports_count,
    ROUND(AVG(age), 0) AS average_age
FROM Employees e
WHERE reports_to IS NOT NULL
GROUP BY reports_to
ORDER BY employee_id
