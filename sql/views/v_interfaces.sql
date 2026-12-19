
CREATE OR REPLACE VIEW v_interfaces AS
SELECT
    i.id,
    i.name AS interface_name,
    i.status,
    d.id AS device_id,
    d.hostname AS device,
    s.name AS site,
    v.tag AS vlan_tag,
    v.name AS vlan_name
FROM interfaces i
JOIN devices d ON i.device_id = d.id
JOIN sites s ON i.site_id = s.id
JOIN vlans v ON i.vlan_id = v.id;
