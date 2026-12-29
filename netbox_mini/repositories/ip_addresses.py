from netbox_mini.models.entities import IpAddress
from netbox_mini.queries import get_query


def create_ip_address(
    conn, interface_id, vlan_id, network_address, prefix_length, address
):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_ip_address"),
            (interface_id, vlan_id, network_address, prefix_length, address),
        )
        return cur.lastrowid


def get_ip_address(conn, ip_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_ip_address"), (ip_id,))
        row = cur.fetchone()
        return IpAddress(**row) if row else None


def list_ip_addresses(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_ip_addresses"))
        return [IpAddress(**row) for row in cur.fetchall()]


def update_ip_address(
    conn, ip_id, interface_id, vlan_id, network_address, prefix_length, address
):
    with conn.cursor() as cur:
        cur.execute(
            get_query("update_ip_address"),
            (interface_id, vlan_id, network_address, prefix_length, address, ip_id),
        )
        return cur.rowcount == 1


def delete_ip_address(conn, ip_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_ip_address"), (ip_id,))
        return cur.rowcount == 1
