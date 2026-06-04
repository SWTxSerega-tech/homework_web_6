SELECT
    s.full_name AS student_name,
    sub.name AS subject_name,
    g.name AS group_name,
    ROUND(AVG(gr.grade), 2) AS average_grade
FROM students s
JOIN groups g ON s.group_id = g.id
JOIN grades gr ON s.id = gr.student_id
JOIN subjects sub ON gr.subject_id = sub.id
WHERE sub.id = 2
GROUP BY s.id, sub.id
ORDER BY average_grade DESC
LIMIT 1;