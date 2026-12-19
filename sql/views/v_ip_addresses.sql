
CREATE OR REPLACE VIEW v_ip_addresses AS
SELECT
    ip.id,
    INET_NTOA(ip.address) AS address,
    CONCAT(
        INET_NTOA(ip.address),
        '/',
        ip.prefix_length
    ) AS cidr,
    INET_NTOA(ip.network_address) AS network_address,
    ip.prefix_length,
    d.hostname AS device,
    i.name AS interface,
    v.tag AS vlan_tag,
    v.name AS vlan_name,
    s.name AS site
FROM ip_addresses ip
JOIN interfaces i ON ip.interface_id = i.id
JOIN devices d ON i.device_id = d.id
JOIN vlans v ON ip.vlan_id = v.id
JOIN sites s ON i.site_id = s.id;
