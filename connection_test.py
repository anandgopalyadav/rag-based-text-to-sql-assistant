from database.connection import get_connection


connection = get_connection()


if connection:

    print("Connection Test: PASSED")

    connection.close()

else:

    print("Connection Test: FAILED")