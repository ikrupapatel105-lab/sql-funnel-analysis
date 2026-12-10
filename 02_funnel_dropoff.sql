WITH stage_counts AS (
    SELECT event_type AS stage,
           COUNT(DISTINCT lead_id) AS leads
    FROM events
    GROUP BY event_type
)
SELECT stage,
       leads,
       LAG(leads) OVER (ORDER BY leads DESC) - leads AS dropped_off,
       ROUND(100.0 * (LAG(leads) OVER (ORDER BY leads DESC) - leads)
             / LAG(leads) OVER (ORDER BY leads DESC), 1) AS drop_off_pct
FROM stage_counts
ORDER BY leads DESC;