from database.connection import connect_to_database


def get_patients_for_doctor(doctor_username):

    connection = connect_to_database()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT patients.patient_id,
               patients.patient_name,
               patients.age,
               patients.medical_info
        FROM patients
        JOIN doctor_patients
        ON patients.patient_id = doctor_patients.patient_id
        WHERE doctor_patients.doctor_username = %s
    """

    cursor.execute(query, (doctor_username,))

    patients = cursor.fetchall()

    cursor.close()
    connection.close()

    return patients