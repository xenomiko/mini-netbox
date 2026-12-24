from netbox_mini.queries import get_query


def create_prefix(conn, vlan_id, network_address, prefix_length):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_prefix"),
            (vlan_id, network_address, prefix_length),
        )
        return cur.rowcount == 1


def get_prefix(conn, vlan_id, network_address, prefix_length):
    with conn.cursor() as cur:
        cur.execute(
            get_query("get_prefix"),
            (vlan_id, network_address, prefix_length),
        )
        return cur.fetchone()


def list_prefixes(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_prefixes"))
        return cur.fetchall()


def update_prefix(conn, old_key, new_key):
    with conn.cursor() as cur:
        cur.execute(get_query("update_prefix"), (*new_key, *old_key))
        return
