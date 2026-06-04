SELECT
    s.full_name AS student_name,
    g.name AS group_name,
    ROUND(AVG(gr.grade), 2) AS average_grade
FROM students s
JOIN groups g ON s.group_id = g.id
JOIN grades gr ON s.id = gr.student_id
GROUP BY s.id
ORDER BY average_grade DESC
LIMIT 5;