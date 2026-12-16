from database.connection import connect_to_database

def get_user_by_username(username):
    connection = connect_to_database()

    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM users WHERE username = %s"

    cursor.execute(query, (username,))

    user = cursor.fetchone()

    cursor.close()
    connection.close()
 
    return user

def update_user_role(username, new_role):
    connection = connect_to_database()
    cursor = connection.cursor()

    query = """
        UPDATE users
        SET role = %s
        WHERE username = %s
    """

    cursor.execute(query, (new_role, username))
    connection.commit()

    cursor.close()
    connection.close()

def get_all_users():
    connection = connect_to_database()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT username, role FROM users"

    cursor.execute(query)
    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users
