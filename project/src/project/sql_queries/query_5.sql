SELECT
    sub.name AS subject_name,
    t.full_name AS teacher_name
FROM teachers t
JOIN subjects sub ON t.id = sub.teacher_id
ORDER BY sub.name ASC;