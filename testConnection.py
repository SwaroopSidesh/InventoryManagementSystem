from database import get_connection


# TEST DATABASE CONNECTION

connection = get_connection()

if connection:

    print("Connection Test Passed!")
    connection.close()

else:

    print("Connection Test Failed!")
