SELECT l.company_size,
       COUNT(DISTINCT l.lead_id) AS enquiries,
       COUNT(DISTINCT CASE WHEN e.event_type = 'purchase' THEN l.lead_id END) AS purchases,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_type = 'purchase' THEN l.lead_id END)
             / COUNT(DISTINCT l.lead_id), 1) AS conversion_pct
FROM leads AS l
JOIN events AS e ON e.lead_id = l.lead_id
GROUP BY l.company_size
ORDER BY conversion_pct DESC;