SELECT
    s.full_name AS student_name,
    t.full_name AS teacher_name,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN students s ON g.student_id = s.id
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE s.full_name = 'Erin Dixon' AND t.full_name = 'Jenny Hudson'
ORDER BY average_grade DESC