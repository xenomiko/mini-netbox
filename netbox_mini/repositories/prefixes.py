from netbox_mini.models.entities import Prefix
from netbox_mini.queries import get_query


def create_prefix(conn, vlan_id, network_address, prefix_length):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_prefix"), (vlan_id, network_address, prefix_length)
        )
        return cur.rowcount == 1


def get_prefix(conn, vlan_id, network_address, prefix_length):
    with conn.cursor() as cur:
        cur.execute(get_query("get_prefix"), (vlan_id, network_address, prefix_length))
        row = cur.fetchone()
        return Prefix(**row) if row else None


def list_prefixes(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_prefixes"))
        return [Prefix(**row) for row in cur.fetchall()]


def update_prefix(conn, old_key, new_key):
    with conn.cursor() as cur:
        cur.execute(get_query("update_prefix"), (*new_key, *old_key))
        return cur.rowcount == 1


def delete_prefix(conn, vlan_id, network_address, prefix_length):
    with conn.cursor() as cur:
        cur.execute(
            get_query("delete_prefix"), (vlan_id, network_address, prefix_length)
        )
        return cur.rowcount == 1
