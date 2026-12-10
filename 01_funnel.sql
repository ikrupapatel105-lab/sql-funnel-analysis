SELECT event_type AS stage,
       COUNT(DISTINCT lead_id) AS leads
FROM events
GROUP BY event_type
ORDER BY leads DESC;