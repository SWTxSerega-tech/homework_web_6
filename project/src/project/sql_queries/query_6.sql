SELECT
    gr.name AS group_name,
    s.full_name AS student_name
FROM students s
JOIN groups gr ON s.group_id = gr.id
WHERE gr.id = 1
ORDER BY s.full_name ASC;