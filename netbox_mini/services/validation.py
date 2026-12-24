import re

from netbox_mini.repositories import interfaces


def validate(conn, function_name, args):
    slug = args.get("slug")
    if slug is not None and not re.fullmatch(r"[a-z0-9-]+", slug):
        raise ValueError("Slug may contain only a-z, 0-9 and hyphens")

    hostname = args.get("hostname")
    if hostname is not None and not re.fullmatch(
        r"[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?", hostname
    ):
        raise ValueError("Invalid hostname: use letters, numbers and inner hyphens")

    if function_name in ("create_link", "update_link"):
        a = interfaces.get_interface(conn, args["interface_a"])
        b = interfaces.get_interface(conn, args["interface_b"])
        if a and b and a["device_id"] == b["device_id"]:
            raise ValueError("Cannot link two interfaces on the same device")
