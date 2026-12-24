from netbox_mini.queries import get_query


def create_vlan(conn, site_id, tag, name):
    with conn.cursor() as cur:
        cur.execute(get_query("create_vlan"), (site_id, tag, name))
        return cur.lastrowid


def get_vlan(conn, vlan_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_vlan"), (vlan_id,))
        return cur.fetchone()


def list_vlans(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_vlans"))
        return cur.fetchall()


def update_vlan(conn, vlan_id, site_id, tag, name):
    with conn.cursor() as cur:
        cur.execute(get_query("update_vlan"), (site_id, tag, name, vlan_id))
        return cur.rowcount == 1


def delete_vlan(conn, vlan_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_vlan"), (vlan_id,))
        return cur.rowcount == 1
