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