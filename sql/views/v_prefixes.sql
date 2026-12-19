
CREATE OR REPLACE VIEW v_prefixes AS
SELECT
    p.vlan_id,
    v.tag AS vlan_tag,
    v.name AS vlan_name,
    s.name AS site,
    INET_NTOA(p.network_address) AS network_address,
    p.prefix_length,
    CONCAT(
        INET_NTOA(p.network_address),
        '/',
        p.prefix_length
    ) AS prefix
FROM prefixes p
JOIN vlans v ON p.vlan_id = v.id
JOIN sites s ON v.site_id = s.id;
