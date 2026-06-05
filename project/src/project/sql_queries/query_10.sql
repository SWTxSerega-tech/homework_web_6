SELECT DISTINCT
    sub.name AS subject_name,
    s.full_name AS student_full_name,
    t.full_name AS teacher_full_name
FROM subjects sub
JOIN teachers t ON sub.teacher_id = t.id
JOIN grades gr ON sub.id = gr.subject_id
JOIN students s ON gr.student_id = s.id
WHERE t.id = 1 AND s.id = 2
ORDER BY t.full_name, s.full_name, sub.name ASC