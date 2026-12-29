from netbox_mini.models.entities import Role
from netbox_mini.queries import get_query


def create_role(conn, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("create_role"), (name, slug))
        return cur.lastrowid


def get_role(conn, role_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_role"), (role_id,))
        row = cur.fetchone()
        return Role(**row) if row else None


def list_roles(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_roles"))
        return [Role(**row) for row in cur.fetchall()]


def update_role(conn, role_id, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("update_role"), (name, slug, role_id))
        return cur.rowcount == 1


def delete_role(conn, role_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_role"), (role_id,))
        return cur.rowcount == 1
