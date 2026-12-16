#### MedGuard ###
medical data security system 

medguard is a python based application designed to demonstrate secure access control and user management for medical information.

## Features ##
- user authentication : login system with password hashing using bycrypt.
- role-based access control: separate dashboards for doctors and security administrators.
- pastient data access:doctor can access only the patients assigned to thier account.
- access loggind:records successuful and failed login attempts in a mysql database.
- permission management: allows the security administrator to change user roles.

## technologies used
- python
- tkinter
- mysql
- mysql connector
- bcrypt

## project structure
MedGuard/ 
├── auth/
│   ├── login.py
│   └── permissions.py
├── dashboard/
│   ├── admin.py
│   └── doctor.py
├── database/
│   ├── connection.py
│   ├── logs.py
│   ├── patient.py
│   └── users.py
├── security/
│   └── passwords.py
├── main.py
├── requirements.txt
└── README.md


## installation 
1. clone the repository.
2. install the required dependencies
pip install -r requirements.txt

3. Create a MySQL database named "medguard".
4. Configure the required database tables.
5. Set the "MEDGUARD_DB_PASSWORD" environment variable to your MySQL password.
6. Run the application:

python main.py

## project status
MedGuard is a personal educational project currently under development.

## security note
This project is a prototype for educational purposes. It is not intended for use with real patient data or in a production healthcare environment.