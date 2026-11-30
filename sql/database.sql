create database mini_netbox ;
use mini_netbox ;

create table sites(
    id int primary key auto_increment,
    name varchar(100) not null unique,
    slug varchar(50) not null unique,
    unique (name,slug)
) engine=InnoDB;

create table devices(
    name varchar(100) primary key ,
    site_id int not null,
    hostname varchar(100) not null,
    device_type varchar(100) not null,
    status ENUM('active', 'offline', 'staged','failed') NOT NULL DEFAULT 'active',
    primary_ip int not null,
    device_role int not null,
    unique (site_id, hostname),
    unique (name,site_id),
    foreign key (site_id) references sites(id)
    foreign key (device_type) references device_type(id),
    foreign key (primary_ip) references ip_addresse(id),
    foreign key (device_role) references Role(id)
) engine=InnoDB;

create table Role(
    id int not null primary key,
    name varchar(100) not null ,
    slug varchar(50) not null check
)

create table manufacturer(
    id int not null primary key,
    name varchar(100) not null,
    slug varchar(50) not null
)

device_type(
    id int not null primary key,
    manufacturer_id int not null,
    model varchar(100) not null,
    slug varchar(50) not null,
    foreign key (manufacturer_id) references manufacturer(id)
)

create table vlans(
    id int primary key auto_increment,
    site_id int not null,
    tag int not null check (tag >= 1 and tag <= 4094),
    name varchar(100) not null,
    unique (site_id, tag),
    unique (id,site_id),
    foreign key (site_id) references sites(id)
)engine=InnoDB;

create table interfaces(
    id int primary key auto_increment,
    device_id int not null,
    name varchar(100) not null,
    status ENUM('active', 'offline') NOT NULL DEFAULT 'active',
    unique(device_id, name),
    unique(id, vlan_id),
    foreign key (device_id) references devices(id),
) engine=InnoDB;

create table ip_addresses(
    id int primary key auto_increment,
    interface_id int not null,
    address int unsigned not null,
    foreign key (interface_id, vlan_id)
    references interfaces(id, vlan_id),

    foreign key (vlan_id, network_address, prefix_length)
    references prefixes(vlan_id, network_address, prefix_length),

    check (address >= network_address and address < network_address + (1 << (32 - prefix_length)))
) engine=InnoDB;

create table platforms(
    id int not null primary key,
    name varchar(100) not null,
    slug varchar(50) not null
) engine=InnoDB;
