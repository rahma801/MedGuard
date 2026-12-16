import mysql.connector
import os

def connect_to_database():
    connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MEDGUARD_DB_PASSWORD"),
    database="medguard"
    )

    return connection