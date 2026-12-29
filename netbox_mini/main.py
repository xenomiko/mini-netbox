import inspect
from dataclasses import asdict, is_dataclass

import pymysql

from netbox_mini.db import transaction
from netbox_mini.repositories import (
    devices,
    interfaces,
    ip_addresses,
    links,
    manufacturers,
    prefixes,
    reports,
    roles,
    sites,
    vlans,
)
from netbox_mini.services import provisioning
from netbox_mini.services.errors import explain
from netbox_mini.services.validation import validate

TABLES = {
    "site": sites,
    "role": roles,
    "manufacturer": manufacturers,
    "device": devices,
    "vlan": vlans,
    "interface": interfaces,
    "prefix": prefixes,
    "ip_address": ip_addresses,
    "link": links,
    "report": reports,
}

CHOICES = {
    "site_id": (sites.list_sites, lambda s: s.name),
    "role_id": (roles.list_roles, lambda r: r.name),
    "manufacturer_id": (manufacturers.list_manufacturers, lambda m: m.name),
    "device_id": (devices.list_devices, lambda d: d.hostname),
    "vlan_id": (vlans.list_vlans, lambda v: f"{v.name} (tag {v.tag}, {v.site_name})"),
    "interface_id": (interfaces.list_interfaces, lambda i: f"{i.hostname} {i.name}"),
    "ip_id": (
        ip_addresses.list_ip_addresses,
        lambda ip: f"{ip.address} ({ip.hostname})",
    ),
    "link_id": (
        links.list_links,
        lambda l: f"{l.device_a} {l.interface_a_name} <-> "
        f"{l.device_b} {l.interface_b_name}",
    ),
}
CHOICES["interface_a"] = CHOICES["interface_b"] = CHOICES["interface_id"]


def find_function(command):
    table, action = command.split()
    module = TABLES[table]
    if command == "prefix update":
        raise ValueError(command)
    if command == "device provision":
        return provisioning.create_device_with_interfaces
    if table == "device" and action.endswith("_primary_ip"):
        return getattr(devices, action)
    if action == "list":
        table = module.__name__.split(".")[-1]
    return getattr(module, f"{action}_{table}")


def show_choices(name):
    if name not in CHOICES:
        return
    list_function, label = CHOICES[name]
    with transaction() as conn:
        for item in list_function(conn):
            print(f"  {item.id}: {label(item)}")


def ask_arguments(function):
    arguments = {}
    parameters = list(inspect.signature(function).parameters.values())
    for p in parameters[1:]:
        show_choices(p.name)
        value = input(f"{p.name}: ").strip()
        if value:
            numeric = p.name.endswith("_id") or p.name in (
                "tag",
                "prefix_length",
                "interface_a",
                "interface_b",
            )
            arguments[p.name] = int(value) if numeric else value
        elif p.default is p.empty:
            raise ValueError(f"{p.name} is required")
    return arguments


def show(result):
    if isinstance(result, list):
        result = [asdict(r) if is_dataclass(r) else r for r in result]
    elif is_dataclass(result):
        result = asdict(result)

    if result is True:
        print("Done")
    elif result is False:
        print("No matching record, nothing changed")
    elif result is None or not isinstance(result, (int, dict)) and not result:
        print("Not found")
    elif isinstance(result, int):
        print("Created with ID", result)
    else:
        rows = result if isinstance(result, list) else [result]
        columns = list(rows[0])
        widths = {c: max(len(c), *(len(str(row[c])) for row in rows)) for c in columns}
        print("  ".join(c.ljust(widths[c]) for c in columns))
        for row in rows:
            print("  ".join(str(row[c]).ljust(widths[c]) for c in columns))


def main():
    while True:
        command = input("\n> ").strip()
        if command == "quit":
            break
        try:
            function = find_function(command)
        except (ValueError, KeyError, AttributeError):
            print("Use: <table> <action>, for example: site list or report devices")
            continue

        try:
            arguments = ask_arguments(function)
            with transaction() as conn:
                validate(conn, function.__name__, arguments)
                result = function(conn, **arguments)
            show(result)
        except ValueError as error:
            print("Invalid input:", error)
        except pymysql.MySQLError as error:
            print(explain(error))


if __name__ == "__main__":
    main()
