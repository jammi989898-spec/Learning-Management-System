



from database import get_connection, close_connection

conn = get_connection()


cur = conn.cursor()

cur.execute("SELECT 1")
result = cur.fetchone()
print(result)



close_connection(conn, cur) 