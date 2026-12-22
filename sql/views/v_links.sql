
CREATE OR REPLACE VIEW v_links AS
SELECT
    l.id,
    l.status,

    l.interface_a_id,
    da.hostname AS device_a,
    ia.name AS interface_a,
    sa.name AS site_a,

    l.interface_b_id,
    db.hostname AS device_b,
    ib.name AS interface_b,
    sb.name AS site_b

FROM links l

JOIN interfaces ia ON l.interface_a_id = ia.id
JOIN devices da ON ia.device_id = da.id
JOIN sites sa ON ia.site_id = sa.id

JOIN interfaces ib ON l.interface_b_id = ib.id
JOIN devices db ON ib.device_id = db.id
JOIN sites sb ON ib.site_id = sb.id;
