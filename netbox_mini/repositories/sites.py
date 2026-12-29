from netbox_mini.models.entities import Site
from netbox_mini.queries import get_query


def create_site(conn, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("create_site"), (name, slug))
        return cur.lastrowid


def get_site(conn, site_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_site"), (site_id,))
        row = cur.fetchone()
        return Site(**row) if row else None


def list_sites(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_sites"))
        return [Site(**row) for row in cur.fetchall()]


def update_site(conn, site_id, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("update_site"), (name, slug, site_id))
        return cur.rowcount == 1


def delete_site(conn, site_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_site"), (site_id,))
        return cur.rowcount == 1
