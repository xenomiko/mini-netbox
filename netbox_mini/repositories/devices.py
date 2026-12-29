from netbox_mini.models.entities import Device
from netbox_mini.queries import get_query


def create_device(
    conn, site_id, role_id, manufacturer_id, hostname, device_type, status="active"
):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_device"),
            (site_id, role_id, manufacturer_id, hostname, device_type, status),
        )
        return cur.lastrowid


def get_device(conn, device_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_device"), (device_id,))
        row = cur.fetchone()
        return Device(**row) if row else None


def list_devices(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_devices"))
        return [Device(**row) for row in cur.fetchall()]


def update_device(
    conn, device_id, role_id, manufacturer_id, hostname, device_type, status
):
    with conn.cursor() as cur:
        cur.execute(
            get_query("update_device"),
            (role_id, manufacturer_id, hostname, device_type, status, device_id),
        )
        return cur.rowcount == 1


def delete_device(conn, device_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_device"), (device_id,))
        return cur.rowcount == 1


def set_primary_ip(conn, device_id, ip_id):
    with conn.cursor() as cur:
        cur.execute(get_query("set_device_primary_ip"), (ip_id, device_id))
        return cur.rowcount == 1


def clear_primary_ip(conn, device_id):
    with conn.cursor() as cur:
        cur.execute(get_query("clear_device_primary_ip"), (device_id,))
        return cur.rowcount == 1
