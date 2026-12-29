from netbox_mini.models.entities import Link
from netbox_mini.queries import get_query


def create_link(conn, interface_a, interface_b, status="connected"):
    with conn.cursor() as cur:
        cur.execute(
            get_query("create_link"),
            (interface_a, interface_b, interface_a, interface_b, status),
        )
        return cur.lastrowid


def get_link(conn, link_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_link"), (link_id,))
        row = cur.fetchone()
        return Link(**row) if row else None


def list_links(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_links"))
        return [Link(**row) for row in cur.fetchall()]


def update_link(conn, link_id, interface_a, interface_b, status):
    with conn.cursor() as cur:
        cur.execute(
            get_query("update_link"),
            (interface_a, interface_b, interface_a, interface_b, status, link_id),
        )
        return cur.rowcount == 1


def delete_link(conn, link_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_link"), (link_id,))
        return cur.rowcount == 1
