SELECT contest_id,
       ROUND(COUNT(DISTINCT user_id) * 100 / (SELECT COUNT(*) FROM Users), 2) AS percentage
# SELECT COUNT(*) FROM Users is a subquery, count of num rows in Users
FROM Register
GROUP BY contest_id
ORDER BY percentage DESC, contest_id ASC
