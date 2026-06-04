SELECT 
    sub.name AS subject_name,
    s.full_name AS student_full_name,
    gr.date_received AS date_received
FROM students s
JOIN grades gr ON s.id = gr.student_id
JOIN subjects sub ON gr.subject_id = sub.id
WHERE s.full_name = 'David Kim'
ORDER BY sub.name, s.full_name, gr.date_received 