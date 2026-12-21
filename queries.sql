SELECT * FROM devices WHERE status = 'Repair';
SELECT device_type, COUNT(*) AS total_count FROM devices GROUP BY device_type;
SELECT device_id, device_type, status FROM devices WHERE assigned_to = 'Lab A';
