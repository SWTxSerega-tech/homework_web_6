SELECT
    s.full_name AS student_name,
    t.full_name AS teacher_name,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN students s ON g.student_id = s.id
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE s.id = 11 AND t.id = 2
ORDER BY average_grade DESC