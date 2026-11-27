SELECT F.name
FROM Employee AS E
JOIN Employee AS F ON E.managerId = F.id
GROUP BY F.id, F.name
HAVING COUNT(*) >= 5



