import psycopg2

print("Python app is running")

conn = psycopg2.connect(
    host="db",
    database="mydb",
    user="admin",
    password="secret"
)

print("Connected to database successfully")
