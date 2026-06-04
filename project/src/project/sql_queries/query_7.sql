SELECT 
    s.full_name AS student_name,
    sub.name AS subject_name,
    gr.name AS group_name,
    g.grade AS grade
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g ON s.id = g.student_id
JOIN subjects sub ON g.subject_id = sub.id
WHERE sub.id = 5 AND gr.id = 1
ORDER BY grade ASC;
