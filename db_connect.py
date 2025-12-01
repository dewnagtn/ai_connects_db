import psycopg2
from psycopg2.extras import RealDictCursor

conn = psycopg2.connect(
    host="172.20.224.149",
    port=5444,     # Your server IP
    database="test_db",         # Replace with your database name
    user="mubasher_oms",            # Replace with your DB username
    password="your_password"    # Replace with your DB password
)

cursor = conn.cursor(cursor_factory=RealDictCursor)

# Test query
cursor.execute("SELECT * FROM users;")
results = cursor.fetchall()
print(results)
