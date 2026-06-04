SELECT 
    s.full_name AS student_name,
    g.name AS group_name,
    sub.name AS subject_name,
    gr.grade AS grade,
    gr.date_received AS last_lesson_date
FROM grades gr
JOIN students s ON gr.student_id = s.id
JOIN groups g ON s.group_id = g.id
JOIN subjects sub ON gr.subject_id = sub.id
WHERE g.id = 2
  AND sub.id = 4
  AND gr.date_received = (
      SELECT MAX(gr2.date_received)
      FROM grades gr2
      JOIN students s2 ON gr2.student_id = s2.id
      WHERE s2.group_id = 2 
        AND gr2.subject_id = 4
  )
ORDER BY s.full_name ASC;

