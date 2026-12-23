# Write your MySQL query statement below
SELECT class
FROM Courses
GROUP BY class # WHERE: GROUP after, HAVING GROUP before
HAVING COUNT(DISTINCT student) >= 5





