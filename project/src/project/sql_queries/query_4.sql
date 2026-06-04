SELECT
    ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN students s ON g.student_id = s.id
JOIN groups gr ON s.group_id = gr.id
ORDER BY average_grade DESC