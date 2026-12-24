from dataclasses import dataclass


@dataclass
class Site:
    id: int
    name: str
    slug: str


@dataclass
class Role:
    id: int
    name: str
    slug: str


@dataclass
class Manufacturer:
    id: int
    name: str
    slug: str


@dataclass
class Device:
    id: int
    site_id: int
    role_id: int
    manufacturer_id: int
    hostname: str
    device_type: str
    status: str
    primary_ip_id: int | None


@dataclass
class Vlan:
    id: int
    site_id: int
    site_name: str
    tag: int
    name: str


@dataclass
class Interface:
    id: int
    device_id: int
    hostname: str
    site_id: int
    site_name: str
    vlan_id: int
    vlan_tag: int
    name: str
    status: str


@dataclass
class Prefix:
    vlan_id: int
    network_address: str
    prefix_length: int
    vlan_tag: int | None = None  # only in list
    vlan_name: str | None = None  # only in list


@dataclass
class IpAddress:
    id: int
    interface_id: int
    interface_name: str
    vlan_id: int
    vlan_tag: int
    network_address: str
    prefix_length: int
    address: str
    hostname: str | None = None  # only in list


@dataclass
class Link:
    id: int
    interface_a_id: int
    interface_a_name: str
    device_a: str
    interface_b_id: int
    interface_b_name: str
    device_b: str
    status: str
