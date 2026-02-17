import mysql.connector

conn = mysql.connector.connect(
    host = "sql12.freesqldatabase.com",
    username = "sql12816968",
    password = "zW4EGNRSEk",
    database = "sql12816968",
    port=3306,
    autocommit=True,
    connection_timeout=30
)

csr = conn.cursor()