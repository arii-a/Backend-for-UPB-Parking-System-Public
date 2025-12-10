import psycopg2
import sys
from config import database, username, password, host, port

def connect_to_db(database, username, password, host, port):
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=database,
            user=username,
            password=password,
            host=host,
            port=port
        )
        return conn
    except psycopg2.Error as e:
        print("Error connecting to the database:", e)
        sys.exit(1)
    except Exception as e:
        print("An unexpected error occurred:", e)
        sys.exit(1)
       
       