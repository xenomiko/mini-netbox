from netbox_mini.queries import get_query


def devices_report(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("report_devices"))
        return cur.fetchall()


def links_report(conn):
    with conn.cursor() as cur:
        cur.execute(get_query("report_links"))
        return cur.fetchall()
