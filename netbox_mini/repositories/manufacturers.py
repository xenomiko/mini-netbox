from netbox_mini.queries import get_query


def create_manufacturer(conn, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("create_manufacturer"), (name, slug))
        return cur.lastrowid


def get_manufacturer(conn, manufacturer_id):
    with conn.cursor() as cur:
        cur.execute(get_query("get_manufacturer"), (manufacturer_id,))
        return cur.fetchone()


def list_manufacturers(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("list_manufacturers"))
        return cur.fetchall()


def update_manufacturer(conn, manufacturer_id, name, slug):
    with conn.cursor() as cur:
        cur.execute(get_query("update_manufacturer"), (name, slug, manufacturer_id))
        return cur.rowcount == 1


def delete_manufacturer(conn, manufacturer_id):
    with conn.cursor() as cur:
        cur.execute(get_query("delete_manufacturer"), (manufacturer_id,))
        return cur.rowcount == 1
