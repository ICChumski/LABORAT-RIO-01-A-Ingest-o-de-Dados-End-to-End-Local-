-- 1. Tipo de evento mais frequente
SELECT event_type, COUNT(*) AS total_eventos
FROM fact_events
GROUP BY event_type
ORDER BY total_eventos DESC;

-- 2. Top 10 produtos mais visualizados
SELECT product_id, COUNT(*) AS total_views
FROM fact_events
WHERE event_type = 'view'
GROUP BY product_id
ORDER BY total_views DESC
LIMIT 10;

-- 3. Top 10 marcas com mais ocorrências de compra
SELECT p.brand, COUNT(*) AS total_compras
FROM fact_events f
JOIN dim_product p ON f.product_id = p.product_id
WHERE f.event_type = 'purchase'
GROUP BY p.brand
ORDER BY total_compras DESC
LIMIT 10;

-- 4. Horas do dia com maior volume de eventos
SELECT d.hour, COUNT(*) AS total_eventos
FROM fact_events f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.hour
ORDER BY total_eventos DESC;

-- 5. Ticket médio das compras
SELECT AVG(price) AS ticket_medio
FROM fact_events
WHERE event_type = 'purchase';