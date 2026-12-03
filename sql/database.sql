create table sites(
    id int primary key auto_increment,
    name varchar(100) not null unique,
    slug varchar(50) not null unique
) engine=InnoDB;

create table roles(
    id int primary key auto_increment,
    name varchar(100) not null unique,
    slug varchar(50) not null unique
) engine=InnoDB;

create table manufacturers(
    id int primary key auto_increment,
    name varchar(100) not null unique,
    slug varchar(50) not null unique
) engine=InnoDB;

create table devices(
    id int primary key auto_increment,
    site_id int not null,
    role_id int not null,
    manufacturer_id int not null,
    hostname varchar(100) not null,
    device_type varchar(100) not null,
    status enum('active','offline','staged','failed') not null default 'active',
    primary_ip_id int null,                 -- filled in after ip_addresses exists
    unique (site_id, hostname),
    unique (id, site_id),
    foreign key (site_id) references sites(id),
    foreign key (role_id) references roles(id),
    foreign key (manufacturer_id) references manufacturers(id)
) engine=InnoDB;

create table vlans(
    id int primary key auto_increment,
    site_id int not null,
    tag int not null check (tag between 1 and 4094),
    name varchar(100) not null,
    unique (site_id, tag),
    unique (id, site_id),
    foreign key (site_id) references sites(id)
) engine=InnoDB;

create table interfaces(
    id int primary key auto_increment,
    device_id int not null,
    site_id int not null,
    vlan_id int not null,
    name varchar(100) not null,
    status enum('active','offline','staged','failed') not null default 'active',
    unique (device_id, name),
    unique (id, vlan_id),
    foreign key (device_id, site_id) references devices(id, site_id),
    foreign key (vlan_id, site_id) references vlans(id, site_id)
) engine=InnoDB;

create table prefixes(
    vlan_id int not null,
    network_address int unsigned not null,
    prefix_length int unsigned not null check (prefix_length <= 32),
    primary key (vlan_id, network_address, prefix_length),
    foreign key (vlan_id) references vlans(id),
    check ((network_address & ((0xFFFFFFFF << (32 - prefix_length)) & 0xFFFFFFFF)) = network_address)
) engine=InnoDB;

create table ip_addresses(
    id int primary key auto_increment,
    interface_id int not null,
    vlan_id int not null,
    network_address int unsigned not null,
    prefix_length int unsigned not null,
    address int unsigned not null,
    unique (vlan_id, address),
    foreign key (interface_id, vlan_id) references interfaces(id, vlan_id),
    foreign key (vlan_id, network_address, prefix_length)
        references prefixes(vlan_id, network_address, prefix_length),
    check (address >= network_address
           and address < network_address + (1 << (32 - prefix_length)))
) engine=InnoDB;

create table links(
    id int primary key auto_increment,
    interface_a_id int not null,
    interface_b_id int not null,
    status enum('connected','planned','decommissioned') not null default 'connected',
    unique (interface_a_id),
    unique (interface_b_id),
    foreign key (interface_a_id) references interfaces(id),
    foreign key (interface_b_id) references interfaces(id),
    check (interface_a_id < interface_b_id)
) engine=InnoDB;

alter table devices
    add foreign key (primary_ip_id) references ip_addresses(id);
