-- 1. Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices_clean
WHERE status = 'Repair';

-- 2. How many devices are in each status?
SELECT status, COUNT(*) AS device_count
FROM devices_clean
GROUP BY status;

-- 3. Which devices are assigned to individual people (not rooms/stores)?
SELECT device_id, device_type, status, assigned_to
FROM devices_clean
WHERE assigned_to NOT LIKE 'Lab %'
  AND assigned_to <> 'Store';