import os

import mysql.connector

password = os.environ.get("FILESS_DB_PASSWORD")
if not password:
    raise SystemExit("Set FILESS_DB_PASSWORD before running this example.")

try:
    with mysql.connector.connect(
        host="<$hostname>",
        port=int("<$port>"),
        user="<$user>",
        database="<$database>",
        password=password,
        use_pure=True,
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        connection_timeout=10,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT DATABASE()")
            print("Connected to", cursor.fetchone()[0])
except mysql.connector.Error as error:
    raise SystemExit(f"MySQL check failed ({error.errno}). Check the connection details.")
