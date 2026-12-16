from database.connection import connect_to_database


def add_access_log(username, action):

    connection = connect_to_database()
    cursor = connection.cursor()

    query = """
        INSERT INTO access_logs (username, action)
        VALUES (%s, %s)
    """

    cursor.execute(query, (username, action))

    connection.commit()

    cursor.close()
    connection.close()


def get_access_logs():

    connection = connect_to_database()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT username, action, log_time
        FROM access_logs
        ORDER BY log_time DESC
    """

    cursor.execute(query)

    logs = cursor.fetchall()

    cursor.close()
    connection.close()

    return logs