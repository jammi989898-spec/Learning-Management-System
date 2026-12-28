



##os — .env se configuration values read karne ke liye.
##psycopg — Python ko PostgreSQL se connect karne ke liye.
##load_dotenv — .env file ki values environment mein load karne ke liye.

import os     
import psycopg
from dotenv import load_dotenv





def get_connection():
    load_dotenv()  # .env file se environment variables load karna
    conn = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    return conn

def close_connection(conn, cur=None):
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()

        