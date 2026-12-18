
CREATE OR REPLACE VIEW v_devices AS
SELECT
    d.id,
    d.hostname,
    d.device_type,
    d.status,
    s.name AS site,
    r.name AS role,
    m.name AS manufacturer,
    INET_NTOA(ip.address) AS primary_ip
FROM devices d
JOIN sites s ON d.site_id = s.id
JOIN roles r ON d.role_id = r.id
JOIN manufacturers m ON d.manufacturer_id = m.id
LEFT JOIN ip_addresses ip ON d.primary_ip_id = ip.id;
