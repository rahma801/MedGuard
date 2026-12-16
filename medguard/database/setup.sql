
create database if not exists medguard;
use medguard;

create table if not exists users(
    username varchar(50) primary key,
    password varchar(255) not null,
    role varchar(30) not null
);

create table if not exists patients(
    patient_id int auto_increment primary key,
    patient_name varchar(100) not null,
    age int,
    medical_info text
);

create table if not exists doctor_patients(
    id int auto_increment primary key,
    doctor_username varchar(50) not null,
    patient_id int not null,
    foreign key (doctor_username) references users(username),
    foreign key (patient_id) references patients(patient_id)
);

create table if not exists access_logs(
    log_id int auto_increment primary key,
    username varchar(50),
    action varchar(255) not null,
    log_time timestamp default current_timestamp,
    foreign key (username) references users(username)
);


-- demo users
insert into users (username, password, role) values
(
    "admin",
    "$2b$12$eowck87ti.ypHP1WAUQjYu.svqZZWp/oth9qNfCw/EAJbOtn8Efs6",
    "security_admin"
),
(
    "doctor",
    "$2b$12$O3ScBjLLXXr3EsCtXnmv0.t7XCXD23a5LaqSZtmP9MlzqBTVYyClG",
    "doctor"
),
(
    "doctor2",
    "$2b$12$vOzzXSVUvK/zt1JVwUzgCO3aLQb2299vpnXwmtmmDiYmRmrRAoLsq",
    "doctor"

);

-- demo patients
insert into patients(patient_name, age, medical_info) values
("ahmed", 35, "demo medical record"),
("sara", 28, "demo medical record");
 


-- assign patients to doctors
insert into doctor_patients(doctor_username, patient_id) values
("doctor", 1),
("doctor2", 2);
 