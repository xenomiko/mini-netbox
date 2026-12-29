from netbox_mini.models.entities import Interface
from netbox_mini.queries import get_query


def create_interface(conn, device_id, site_id, vlan_id, name, status="active"):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_interface"), (device_id, site_id, vlan_id, name, status)
        )
        return cur.lastrowid


def get_interface(conn, interface_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_interface"), (interface_id,))
        row = cur.fetchone()
        return Interface(**row) if row else None


def list_interfaces(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_interfaces"))
        return [Interface(**row) for row in cur.fetchall()]


def update_interface(conn, interface_id, device_id, site_id, vlan_id, name, status):
    with conn.cursor() as cur:
        cur.execute(
            get_query("update_interface"),
            (device_id, site_id, vlan_id, name, status, interface_id),
        )
        return cur.rowcount == 1


def delete_interface(conn, interface_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_interface"), (interface_id,))
        return cur.rowcount == 1
