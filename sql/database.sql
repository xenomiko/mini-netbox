create database mini_netbox ;
use mini_netbox ;

create table sites(
    id int primary key auto_increment,
    name varchar(100) not null unique,
<<<<<<< Updated upstream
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
) engine=InnoDB;

create table Role(
    name varchar(100) not null ,
    slug varchar(50) not null check
)

create table manufacturer(
    id int not null primary key,
    name varchar(100) not null,
    slug varchar(50) not null
)

=======
    city varchar(100) not null
) engine=InnoDB;

create table devices(
    id int primary key auto_increment,
    site_id int not null,
    hostname varchar(100) not null,
    device_type varchar(100) not null,
    status varchar(50) not null,
    unique (site_id, hostname),
    unique (id,site_id),
    foreign key (site_id) references sites(id)
) engine=InnoDB;

>>>>>>> Stashed changes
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
    site_id int not null,
    vlan_id int not null,
    name varchar(100) not null,
    status varchar(50) not null,
    unique(device_id, name),
    unique(id, vlan_id),
    foreign key (device_id, site_id) references devices(id, site_id),
    foreign key (vlan_id, site_id) references vlans(id, site_id)
) engine=InnoDB;

create table prefixes(
    vlan_id  int not null,
    network_address int unsigned not null,
    prefix_length int unsigned not null check(prefix_length <= 32),
    primary key (vlan_id, network_address, prefix_length),
    foreign key (vlan_id) references vlans(id)
) engine=InnoDB;

create table ip_addresses(
    id int primary key auto_increment,
    interface_id int not null,
    vlan_id int not null,
    network_address int unsigned not null,
    prefix_length int unsigned not null,
    address int unsigned not null,
    foreign key (interface_id, vlan_id)
    references interfaces(id, vlan_id),

    foreign key (vlan_id, network_address, prefix_length)
    references prefixes(vlan_id, network_address, prefix_length),

    check (address >= network_address and address < network_address + (1 << (32 - prefix_length)))
) engine=InnoDB;

