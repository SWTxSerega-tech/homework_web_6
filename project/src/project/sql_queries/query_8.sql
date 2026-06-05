SELECT 
    sub.name AS subject_name,
    t.full_name AS teacher_full_name,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE t.id = 4
GROUP BY sub.name, t.full_name
ORDER BY average_grade DESC