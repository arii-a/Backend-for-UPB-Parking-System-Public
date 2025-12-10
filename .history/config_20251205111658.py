import psycopg2
import sys

username = "postgres"
password = "1234567890"
host = "localhost"
port = "5432"
database = "parqueo_upb"

DATABASE_URL = f"postgresql://{username}:{password}@{host}:{port}/{database}"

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
       
