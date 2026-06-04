SELECT 
    sub.name AS subject_name,
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN students s ON g.student_id = s.id
JOIN groups gr ON s.group_id = gr.id
WHERE sub.id = 3
GROUP BY gr.id
ORDER BY average_grade DESC
