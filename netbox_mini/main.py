import inspect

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


def find_function(command):
    table, action = command.split()
    module = TABLES[table]
    if command == "prefix update":  # takes two keys, not supported here
        raise ValueError(command)
    if table == "device" and action.endswith("_primary_ip"):
        return getattr(devices, action)
    if action == "list":
        table = module.__name__.split(".")[-1]  # plural, e.g. "sites"
    return getattr(module, f"{action}_{table}")


def ask_arguments(function):
    arguments = {}
    parameters = list(inspect.signature(function).parameters.values())
    for p in parameters[1:]:  # skip conn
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
