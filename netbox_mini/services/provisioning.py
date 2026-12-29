from netbox_mini.repositories import devices, interfaces


def create_device_with_interfaces(
    conn, site_id, role_id, manufacturer_id, hostname, device_type, vlan_id, names
):
    device_id = devices.create_device(
        conn, site_id, role_id, manufacturer_id, hostname, device_type
    )
    for name in names.split(","):
        interfaces.create_interface(conn, device_id, site_id, vlan_id, name.strip())
    return device_id
