from netbox_mini.models.entities import Vlan
from netbox_mini.queries import get_query


def create_vlan(conn, site_id, tag, name):
    with conn.cursor() as cur:
        cur.execute(get_query("create_vlan"), (site_id, tag, name))
        return cur.lastrowid


def get_vlan(conn, vlan_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_vlan"), (vlan_id,))
        row = cur.fetchone()
        return Vlan(**row) if row else None


def list_vlans(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_vlans"))
        return [Vlan(**row) for row in cur.fetchall()]


def update_vlan(conn, vlan_id, site_id, tag, name):
    with conn.cursor() as cur:
        cur.execute(get_query("update_vlan"), (site_id, tag, name, vlan_id))
        return cur.rowcount == 1


def delete_vlan(conn, vlan_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_vlan"), (vlan_id,))
        return cur.rowcount == 1
