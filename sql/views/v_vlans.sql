
CREATE OR REPLACE VIEW v_vlans AS
SELECT
    v.id,
    v.tag,
    v.name,
    v.site_id,
    s.name AS site
FROM vlans v
JOIN sites s ON v.site_id = s.id;
